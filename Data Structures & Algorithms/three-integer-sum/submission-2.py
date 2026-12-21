from collections import defaultdict

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        d = defaultdict(int)
        final = []
        for n in nums:
            d[n] += 1

        nums.sort()
        for i in range(len(nums)):
            d[nums[i]] -= 1

            if i and nums[i] == nums[i-1]:
                continue

            for j in range(i+1,len(nums)):
                d[nums[j]] -= 1
                target = -(nums[i]+nums[j])
                if j-1>i and nums[j] == nums[j-1]:
                    continue

                if d[target] > 0:
                    final.append([nums[i],nums[j],target])

            for k in range(i+1,len(nums)):
                d[nums[k]] += 1

        return final

