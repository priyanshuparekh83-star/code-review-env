task = {
    "name": "easy_syntax_error",
    "description": "Fix a simple syntax error in the given function.",
    "expected_behavior": "The function should compile successfully and calculate the sum of elements in an array.",
    "initial_code": (
        "def sum_array(arr)\n"
        "    total = 0\n"
        "    for num in arr:\n"
        "        total += num\n"
        "    return total\n"
    ),
    "test_cases": (
        "import sys\n"
        "try:\n"
        "    assert sum_array([1, 2, 3]) == 6\n"
        "    assert sum_array([]) == 0\n"
        "    assert sum_array([-1, 1]) == 0\n"
        "    print('All tests passed.')\n"
        "except AssertionError:\n"
        "    print('Failed test case.')\n"
        "    sys.exit(1)\n"
        "except Exception as e:\n"
        "    print(f'Execution error: {e}')\n"
        "    sys.exit(1)\n"
    )
}
