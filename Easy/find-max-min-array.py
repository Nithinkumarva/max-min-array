from typing import List

def findMaxMin(nums: List[int]) -> str:
    print(min(nums),max(nums))

nums = list(map(int, input().split()))
findMaxMin(nums)