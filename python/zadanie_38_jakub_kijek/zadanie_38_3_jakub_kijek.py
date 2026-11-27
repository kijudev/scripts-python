# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.14

from pathlib import Path

DIR = Path(__file__).parent


def quick_sort(nums: list[int]) -> list[int]:
    if len(nums) <= 1:
        return nums

    pivot = nums[len(nums) // 2]
    less = [x for x in nums if x < pivot]
    equal = [x for x in nums if x == pivot]
    greater = [x for x in nums if x > pivot]

    return quick_sort(less) + equal + quick_sort(greater)


with open(DIR / "input.txt") as f:
    nums = [int(x) for x in f.read().split()]

with open(DIR / "output_3.txt", "w") as f:
    f.write(" ".join(map(str, quick_sort(nums))) + "\n")
