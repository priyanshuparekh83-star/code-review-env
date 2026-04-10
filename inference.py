import os
import json
import time
from openai import OpenAI
from env.environment import CodeReviewEnvironment
from env.models import Action

def main():
    api_base_url = os.environ.get("API_BASE_URL", "https://api.openai.com/v1")
    model_name = os.environ.get("MODEL_NAME", "gpt-4")
    hf_token = os.environ.get("HF_TOKEN", "fake_key")
    task_name = "medium"
    env_name = "CodeReviewEnv"
    
    print(f"[START] task={task_name} env={env_name} model={model_name}")
    
    client = OpenAI(
        base_url=api_base_url,
        api_key=hf_token
    )
    
    env = CodeReviewEnvironment()
    obs, info = env.reset(difficulty=task_name)
    
    done = False
    step_n = 0
    total_rewards = []
    MAX_STEPS = 10
    
    system_prompt = (
        "You are an expert AI code reviewer. Your goal is to review and fix the provided buggy codebase.\n"
        "Available actions: 'edit', 'submit', 'comment'.\n"
        "If editing, you MUST provide 'file_path' and 'content' replacing the entire file logic.\n"
        "When completely finished matching all logic, perform a 'submit' action.\n"
        "You MUST output ONLY raw JSON without any markdown tags. "
        "Keys must be string formatted strictly matching action schema: "
        "{\"action_type\": \"edit\", \"file_path\": \"...\", \"content\": \"...\", \"comment\": \"...\"}"
    )
    
    feedback_attr = getattr(obs, "feedback", "")
    files_attr = getattr(obs, "files", {})
    
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": f"Feedback: {feedback_attr}\nFiles: {json.dumps(files_attr)}"}
    ]
    
    start_time = time.time()

    try:
        while not done and step_n < min(env.max_steps, MAX_STEPS):
            if time.time() - start_time > 1100:
                break
                
            step_n += 1
            error_msg = "null"
            raw_action = ""
            action_str = "null"
            reward_val = 0.0
            
            try:
                response = client.chat.completions.create(
                    model=model_name,
                    messages=messages,
                    temperature=0.0,
                    max_tokens=200
                )
                raw_action = (response.choices[0].message.content or "").strip()
                raw_action = raw_action.strip().strip("```").replace("json", "").strip()
                action_str = raw_action[:50].replace("\n", " ").replace("\r", " ").replace(",", ";")
                
                parsed = json.loads(raw_action)
                action = Action(**parsed)
                obs, reward, done, info = env.step(action)
                
            except json.JSONDecodeError as e:
                error_msg = str(e)
                action_str = raw_action[:50].replace("\n", " ").replace("\r", " ").replace(",", ";") if raw_action else "json_error"
                obs, reward, done, info = env.step(Action(action_type="comment", comment="Invalid JSON"))
            except Exception as e:
                error_msg = str(e)
                action_str = "runtime_error"
                obs, reward, done, info = env.step(Action(action_type="comment", comment="Runtime error occurred"))
            
            raw_reward_score = getattr(reward, "score", reward if isinstance(reward, float) else 0.0)
            reward_val = max(0.0, min(1.0, raw_reward_score))
            
            feedback_attr = getattr(obs, "feedback", "")
            test_results_attr = getattr(obs, "test_results", {})
            error_message_attr = getattr(obs, "error_message", "")
            
            messages.append({"role": "assistant", "content": raw_action})
            messages.append({"role": "user", "content": f"Feedback: {feedback_attr}\nTest Results: {json.dumps(test_results_attr)}\nError: {error_message_attr}"})
            
            safe_error = error_msg.replace("\n", " ").replace("\r", " ")
            safe_error = safe_error[:100] if safe_error != "null" else "null"
            
            total_rewards.append(reward_val)
            print(f"[STEP] step={step_n} action={action_str} reward={reward_val:.2f} done={str(done).lower()} error={safe_error}")
            
    except Exception as general_err:
        error_msg = str(general_err)
        safe_error = error_msg.replace("\n", " ").replace("\r", " ")
        safe_error = safe_error[:100]
        print(f"[STEP] step={step_n} action=fatal reward=0.00 done=true error={safe_error}")
        total_rewards.append(0.0)
        
    finally:
        final_score = 0.0
        if total_rewards:
            final_score = sum(total_rewards) / len(total_rewards)
            final_score = max(0.0, min(1.0, final_score))
            
        success = final_score >= 0.8
        r_list = ",".join([f"{r:.2f}" for r in total_rewards])
        print(f"[END] success={str(success).lower()} steps={step_n} score={final_score:.3f} rewards={r_list}")

if __name__ == "__main__":
    main()
