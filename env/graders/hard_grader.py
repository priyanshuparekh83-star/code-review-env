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
        "assert longest_palindrome('babad') in ['bab', 'aba']",
        "assert longest_palindrome('cbbd') == 'bb'",
        "assert longest_palindrome('a') == 'a'",
        "assert longest_palindrome('ac') in ['a', 'c']",
        (
            "import time\n"
            "long_s = 'a' * 1000\n"
            "start = time.time()\n"
            "assert longest_palindrome(long_s) == long_s\n"
            "assert (time.time() - start) < 0.5, 'Performance timeout'\n"
        )
    ]
    
    ratio, penalty = evaluate_tests(code, tests)
    score += ratio * 0.5
    
    penalty += check_anti_cheating(code)
    
    return round(max(0.0, min(1.0, score + penalty)), 2)
