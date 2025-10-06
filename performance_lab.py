def most_frequent(numbers):
    from collections import Counter
    if not numbers:
        return None
    count = Counter(numbers)
    return max(count, key=count.get)

"""
Time and Space Analysis for problem 1:
Best-case: O(n) – we iterate through the list once to count elements
Worst-case: O(n) – same as best, counting and finding max
Average-case: O(n)
Space complexity: O(n) – we store counts for each unique element
Why this approach? Counter is efficient and readable
Could it be optimized? Only slightly by manual counting, but O(n) is optimal
"""


def remove_duplicates(nums):
    seen = set()
    result = []
    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)
    return result

"""
Time and Space Analysis for problem 2:
Best-case: O(n) – all unique elements, we still iterate through once
Worst-case: O(n) – all duplicates, still iterate once
Average-case: O(n)
Space complexity: O(n) – need a set for seen elements
Why this approach? Preserves order and avoids nested loops
Could it be optimized? Not significantly, O(n) is efficient for order-preserving
"""


def find_pairs(nums, target):
    nums_set = set(nums)
    pairs = []
    for num in nums:
        complement = target - num
        if complement in nums_set and (complement, num) not in pairs and (num, complement) not in pairs:
            pairs.append((num, complement))
    return pairs

"""
Time and Space Analysis for problem 3:
Best-case: O(n) – if no pairs found early
Worst-case: O(n^2) – checking for duplicates in pairs list
Average-case: O(n^2) – depends on number of pairs
Space complexity: O(n + m) – n for set, m for output list
Why this approach? Simple to understand and handles uniqueness
Could it be optimized? Yes, using a set to track already-added pairs reduces duplicate checks
"""


def add_n_items(n):
    arr = []
    capacity = 1
    for i in range(1, n + 1):
        if len(arr) >= capacity:
            capacity *= 2
            print(f"Resizing list to capacity {capacity}")
        arr.append(i)
    return arr

"""
Time and Space Analysis for problem 4:
When do resizes happen? When current size reaches capacity
Worst-case for a single append: O(n) – when copying occurs during resizing
Amortized time per append: O(1) – doubling ensures average cost per append is constant
Space complexity: O(n) – store all elements
Why does doubling reduce cost overall? Because the number of expensive resizes is logarithmic in n
"""


def running_total(nums):
    total = 0
    result = []
    for num in nums:
        total += num
        result.append(total)
    return result
