"""Question 1 — Two Sum (Easy)

Given a list of integers nums and a target, return the indices of two
numbers that add up to target.

Preferred example: two_sum([2, 7, 11, 15], 9) -> [0, 1]
"""


def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        need = target - n
        if need in seen:
            return [seen[need], i]
        seen[n] = i
    return []


if __name__ == "__main__":
    result = two_sum([2, 7, 11, 15], 9)
    print("two_sum([2, 7, 11, 15], 9) =", result)
    assert result == [0, 1], f"Expected [0, 1], got {result}"
    print("Expected output: [0, 1]")
