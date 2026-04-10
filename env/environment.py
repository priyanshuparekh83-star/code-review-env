from typing import Tuple, Dict, Any
from env.models import Observation, Action, Reward
from env.tasks import get_task
from env.graders import grade_easy, grade_medium, grade_hard

class CodeReviewEnvironment:
    """
    Code review and bug fixing environment for OpenEnv.
    """
    def __init__(self):
        self.max_steps = 10
        self.steps = 0
        self.workspace: Dict[str, str] = {}
        
        # Internal state
        self.task_def: Dict[str, Any] = {}
        self.task_difficulty = "easy"
        self.last_test_results: Dict[str, Any] = {}
        self.last_error = ""
        
        # Trajectory tracking
        self.previous_score = 0.0
        self.progress_delta = 0.0
        self.last_action_str = ""
        self.target_file = ""

    def _get_grader(self):
        if self.task_difficulty == "medium":
            return grade_medium
        elif self.task_difficulty == "hard":
            return grade_hard
        return grade_easy

    def state(self) -> Observation:
        """Returns the current state of the environment."""
        return Observation(
            feedback="Current environment state.",
            files=self.workspace,
            test_results=self.last_test_results,
            error_message=self.last_error,
            progress_delta=round(self.progress_delta, 3),
            current_score=round(self.previous_score, 3)
        )

    def reset(self, difficulty="easy") -> Tuple[Observation, Dict[str, Any]]:
        self.steps = 0
        self.last_test_results = {}
        self.last_error = ""
        self.previous_score = 0.0
        self.progress_delta = 0.0
        self.last_action_str = ""
        self.task_difficulty = difficulty
        
        # Load abstract deterministic task
        self.task_def = get_task(difficulty)
        self.target_file = "solution.py"
        
        self.workspace = {
            self.target_file: self.task_def["initial_code"]
        }
        
        # Perform initial scoring baseline
        grader = self._get_grader()
        initial_score = grader(
            self.task_def["initial_code"],
            self.workspace[self.target_file],
            ""
        )
        self.previous_score = initial_score
        
        self.last_test_results = {
            "score": round(self.previous_score, 3),
            "passed": self.previous_score >= 0.8
        }
        
        obs = self.state()
        obs.feedback = f"Task: {self.task_def['name']}. {self.task_def['description']}\nExpected: {self.task_def['expected_behavior']}"
        
        return obs, {"message": "Environment reset successfully."}

    def step(self, action: Action) -> Tuple[Observation, Reward, bool, Dict[str, Any]]:
        self.steps += 1
        done = False
        reward = Reward(score=0.0, reason="")
        self.last_error = ""
        
        feedback = f"Step {self.steps}: Action executed."
        
        action_dict = getattr(action, "model_dump", getattr(action, "dict", lambda: {}))()
        current_action_str = str(action_dict)
        if current_action_str == self.last_action_str:
            reward.score -= 0.1
            reward.reason += "Penalty: Repeated the exact same action instead of progressing. "
            feedback = "Warning: Exact same action repeated."
        self.last_action_str = current_action_str
        
        grader = self._get_grader()
        
        if action.action_type == "edit" and action.file_path in self.workspace:
            if action.content is not None:
                self.workspace[action.file_path] = action.content
                feedback = f"Updated {action.file_path}."
                
                explanation = getattr(action, "explanation", "") or getattr(action, "comment", "") or ""
                
                current_score = grader(
                    self.task_def["initial_code"],
                    self.workspace[self.target_file],
                    explanation
                )
                self.progress_delta = current_score - self.previous_score
                
                if self.progress_delta > 0:
                    reward.score += self.progress_delta * 0.8
                    reward.reason += f"Bonus: Improved score by {self.progress_delta:.2f}. "
                elif self.progress_delta < 0:
                    reward.score += self.progress_delta * 0.5
                    reward.reason += f"Penalty: Degraded code quality (dropped by {-self.progress_delta:.2f}). "
                
                if self.progress_delta == 0:
                    reward.score -= 0.03
                    reward.reason += "Penalty: No meaningful progress. "
                
                if self.progress_delta > 0 and current_score > 0.5:
                    reward.score += 0.02
                    reward.reason += "Bonus: Stable improvement. "

                self.previous_score = current_score
                
                self.last_test_results = {
                    "score": round(self.previous_score, 3),
                    "passed": self.previous_score >= 0.8
                }
                
                if getattr(action, "explanation", ""):
                    reward.score += 0.05
                    reward.reason += "Bonus: Provided explanation. "
                    
                reward.score -= 0.01  # Small step penalty for edit actions
                
        elif action.action_type == "comment":
            feedback = f"Comment: {getattr(action, 'comment', '')}"
            reward.score -= 0.02
            
        elif action.action_type == "submit":
            done = True
            explanation = getattr(action, "explanation", "") or getattr(action, "comment", "") or ""
            current_score = grader(
                self.task_def["initial_code"],
                self.workspace[self.target_file],
                explanation
            )
            self.previous_score = current_score
            
            self.last_test_results = {
                "score": round(self.previous_score, 3),
                "passed": self.previous_score >= 0.8
            }
            
            reward.score += current_score * 0.5
            reward.reason += f"Terminal: Submitted target evaluation. Base modifier {current_score:.2f}."
            
            step_decay = self.steps * 0.05
            reward.score -= step_decay * 0.5
            reward.reason += f" Time Step Decay: Penalty applied."
            
            if getattr(action, "explanation", ""):
                reward.score += 0.05
                reward.reason += " Bonus: Provided explanation. "
            
            if current_score >= 0.8:
                feedback = "Submission completely successfully evaluated."
            else:
                feedback = "Submission rejected and penalized."
        else:
            feedback = "Invalid or unrecognized action."
            self.last_error = "Action not supported."
            reward.score -= 0.15
            
        if len(self.workspace.get(self.target_file, "")) > 10000:
            reward.score -= 0.2
            self.last_error = "Code too large"
            
        reward.score += max(0.0, (self.max_steps - self.steps) * 0.01)
        
        if self.steps >= self.max_steps and not done:
            done = True
            feedback += " Max step limit reached."
            
        obs = self.state()
        obs.feedback = feedback
        
        info = {
            "steps": self.steps,
            "previous_score": self.previous_score,
            "progress_delta": self.progress_delta,
        }
        
        reward.score = max(0.0, min(1.0, reward.score))
        reward.score = round(reward.score, 3)
        return obs, reward, done, info
