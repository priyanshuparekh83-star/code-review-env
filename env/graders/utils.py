import ast
import subprocess
import tempfile
import os
import difflib
from typing import List, Tuple

def check_syntax(code: str) -> bool:
    """Returns True if syntax is correct (0.1 maximum reward)."""
    try:
        ast.parse(code)
        return True
    except SyntaxError:
        return False

def check_code_quality(code: str) -> float:
    """Returns a score up to 0.2 based on robust deterministic heuristics."""
    score = 0.2
    lines = code.split("\n")
    if any(len(line) > 120 for line in lines):
        score -= 0.1
    try:
        tree = ast.parse(code)
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and getattr(node.func, "id", "") == "print":
                score -= 0.1
                break
    except:
        pass
    return max(0.0, score)

def evaluate_tests(code: str, test_cases: List[str]) -> Tuple[float, float]:
    """
    Evaluates individual task tests dynamically.
    Returns: (test_pass_ratio, penalty)
    """
    passes = 0
    has_runtime_error = False
    has_timeout = False
    
    for t in test_cases:
        test_script = f"{code}\n\n{t}"
        with tempfile.NamedTemporaryFile(mode="w", suffix=".py", delete=False) as f:
            f.write(test_script)
            temp_path = f.name
            
        try:
            result = subprocess.run(["python", temp_path], capture_output=True, timeout=1.5)
            if result.returncode == 0:
                passes += 1
            else:
                has_runtime_error = True
        except subprocess.TimeoutExpired:
            has_timeout = True
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)
            
    ratio = passes / max(1, len(test_cases))
    
    penalty = 0.0
    if has_runtime_error:
        penalty -= 0.2
    if has_timeout:
        penalty -= 0.3
        
    return ratio, penalty

def check_anti_cheating(code: str) -> float:
    """Anti-cheating logic evaluating AST maps for hardcoded test outputs."""
    try:
        tree = ast.parse(code)
        for node in ast.walk(tree):
            if isinstance(node, ast.If):
                # Checking specifically for literal block matching
                # Example: if input == "babad": return "bab"
                if len(node.body) > 0 and isinstance(node.body[0], ast.Return):
                    val = getattr(node.body[0], 'value', None)
                    if isinstance(val, ast.Constant):
                        return -0.5 # Serious anti-cheating penalty!
    except:
        pass
    return 0.0

def evaluate_diff_similarity(initial_code: str, new_code: str) -> float:
    """Awards agents making minimal, surgically precise edits instead of aggressive overhauls."""
    similarity = difflib.SequenceMatcher(None, initial_code, new_code).ratio()
    if similarity >= 0.85: return 0.1 # High efficiency
    elif similarity < 0.5: return -0.1 # Significant unneeded refactoring
    return 0.0

def evaluate_explanation(explanation: str) -> float:
    """Rewards technical context and reasoning up to 0.1"""
    if not explanation or len(explanation) < 10:
        return 0.0
        
    score = 0.05
    explanation = explanation.lower()
    
    keywords = ["because", "due to", "error", "fix", "issue", "bug", "line", "exception", "logic", "pointer", "index", "loop", "return"]
    found = sum(1 for k in keywords if k in explanation)
    
    if found >= 2: score += 0.05
    return min(0.1, score)
