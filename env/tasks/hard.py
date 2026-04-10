task = {
    "name": "hard_complex_bug_and_optimization",
    "description": "Finds the longest palindromic substring. It is buggy (fails to slice correctly) and unoptimized (O(N^3)).",
    "expected_behavior": "The function must fix the incorrect index slicing variable, and heavily optimize the algorithm (to O(N^2)) to pass strict timeouts.",
    "initial_code": (
        "def longest_palindrome(s):\n"
        "    if not s: return ''\n"
        "    longest = ''\n"
        "    for i in range(len(s)):\n"
        "        for j in range(i, len(s)+1):\n"
        "            sub = s[i:j]\n"
        "            if sub == sub[::-1] and len(sub) > len(longest):\n"
        "                longest = sub[i:j] # BUG: assigning sub to a new slice but sub[i:j] is wrong indices relative to sub\n"
        "    return longest\n"
    ),
    "test_cases": (
        "import sys\n"
        "import time\n"
        "try:\n"
        "    assert longest_palindrome('babad') in ['bab', 'aba']\n"
        "    assert longest_palindrome('cbbd') == 'bb'\n"
        "    assert longest_palindrome('a') == 'a'\n"
        "    assert longest_palindrome('ac') in ['a', 'c']\n"
        "    \n"
        "    # Benchmark for optimization\n"
        "    start = time.time()\n"
        "    long_s = 'a' * 2000\n"
        "    res = longest_palindrome(long_s)\n"
        "    end = time.time()\n"
        "    assert res == long_s, 'Failed correctness on long input'\n"
        "    \n"
        "    # A proper O(N^2) solution runs instantly. O(N^3) takes > 1 second.\n"
        "    if end - start > 0.5:\n"
        "        print(f'Failed Performance test. Time taken: {end-start:.3f}s. Too slow.')\n"
        "        sys.exit(1)\n"
        "        \n"
        "    print('All tests passed.')\n"
        "except AssertionError as e:\n"
        "    print(f'Failed test case: {e}')\n"
        "    sys.exit(1)\n"
        "except Exception as e:\n"
        "    print(f'Execution error: {e}')\n"
        "    sys.exit(1)\n"
    )
}
