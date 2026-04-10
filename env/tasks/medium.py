task = {
    "name": "medium_logical_bug",
    "description": "A function meant to find the maximum sub-array sum using Kadane's algorithm. It has a logical flaw for entirely negative arrays.",
    "expected_behavior": "The function should correctly handle an array of all negative numbers by returning the maximum single element instead of 0.",
    "initial_code": (
        "def max_subarray(arr):\n"
        "    if not arr:\n"
        "        return 0\n"
        "    max_so_far = 0\n"
        "    current_max = 0\n"
        "    for x in arr:\n"
        "        current_max = max(0, current_max + x)\n"
        "        max_so_far = max(max_so_far, current_max)\n"
        "    return max_so_far\n"
    ),
    "test_cases": (
        "import sys\n"
        "try:\n"
        "    assert max_subarray([1, 2, -1, 3]) == 5\n"
        "    assert max_subarray([-3, -5, -2]) == -2\n"
        "    assert max_subarray([-10]) == -10\n"
        "    assert max_subarray([2, -1, 2, 3, 4, -5]) == 10\n"
        "    print('All tests passed.')\n"
        "except AssertionError:\n"
        "    print('Failed test case: Incorrect logical output.')\n"
        "    sys.exit(1)\n"
        "except Exception as e:\n"
        "    print(f'Execution error: {e}')\n"
        "    sys.exit(1)\n"
    )
}
