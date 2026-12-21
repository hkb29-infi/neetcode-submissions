class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        final = []
        for index, num in enumerate(nums):

            left = index + 1
            right = len(nums) - 1

            if num > 0:
                break
            if index > 0 and num == nums[index -1]:
                continue
            
            while left < right:
                curr_sum = num + nums[left] + nums[right]

                if curr_sum > 0:
                    right -= 1
                elif curr_sum < 0:
                    left += 1
                else:
                    final.append([num,nums[left],nums[right]])
                    right -= 1
                    left += 1

                    while left < len(nums) and nums[left] == nums[left-1]:
                        left+= 1
        return final
