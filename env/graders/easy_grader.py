from .utils import check_syntax, check_code_quality, evaluate_tests, check_anti_cheating, evaluate_diff_similarity, evaluate_explanation

def grade(initial_code: str, code: str, explanation: str) -> float:
    score = 0.0
    
    # 1. Syntax (0.1 max)
    if check_syntax(code):
        score += 0.1
    else:
        return 0.0 # Breaks logic cleanly.
        
    # 2. Quality (0.2 max)
    score += check_code_quality(code)
    
    # 3. Code Explanations & Diff Mapping (0.2 max)
    score += evaluate_explanation(explanation)
    score += evaluate_diff_similarity(initial_code, code)
    
    # 4. Tests (0.5 max)
    tests = [
        "assert sum_array([1, 2, 3]) == 6",
        "assert sum_array([]) == 0",
        "assert sum_array([-1, 1]) == 0"
    ]
    ratio, penalty = evaluate_tests(code, tests)
    score += ratio * 0.5
    
    # 5. Anti-cheating logic evaluating raw AST models
    penalty += check_anti_cheating(code)
    
    # Aggregated bounds calculation
    return round(max(0.0, min(1.0, score + penalty)), 2)
