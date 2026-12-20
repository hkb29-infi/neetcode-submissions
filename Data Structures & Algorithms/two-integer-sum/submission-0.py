
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}

        for i, num in enumerate(nums):

            if target - num in d:
                return [d[target-num],i]
            if num not in d:
                d[num] = i

        return None