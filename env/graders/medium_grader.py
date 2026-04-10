from .utils import check_syntax, check_code_quality, evaluate_tests, check_anti_cheating, evaluate_diff_similarity, evaluate_explanation

def grade(initial_code: str, code: str, explanation: str) -> float:
    score = 0.0
    if check_syntax(code):
        score += 0.1
    else:
        return 0.0
        
    score += check_code_quality(code)
    score += evaluate_explanation(explanation)
    score += evaluate_diff_similarity(initial_code, code)
    
    tests = [
        "assert max_subarray([1, 2, -1, 3]) == 5",
        "assert max_subarray([-3, -5, -2]) == -2",
        "assert max_subarray([-10]) == -10",
        "assert max_subarray([2, -1, 2, 3, 4, -5]) == 10",
        "assert max_subarray([]) == 0"
    ]
    ratio, penalty = evaluate_tests(code, tests)
    score += ratio * 0.5
    
    penalty += check_anti_cheating(code)
    
    return round(max(0.0, min(1.0, score + penalty)), 2)
