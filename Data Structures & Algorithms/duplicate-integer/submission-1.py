from collections import defaultdict

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        return len(nums) != len(set(nums))
        # d = defaultdict(int)

        # for n in nums:
        #     d[n] += 1
        #     if d[n] > 1:
        #         return True
        
        # return False
