class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:   
        nums = list(enumerate(nums))
        complement = {}
        for i in range(len(nums)):
            if i < len(nums)-1 and nums[i][1] + nums[i+1][1] == target:
                return [nums[i][0], nums[i+1][0]]
            elif target - nums[i][1] in complement:
                return [complement[target - nums[i][1]], nums[i][0]]
            else:
                complement[nums[i][1]] = nums[i][0]
                

# Test cases           
print(Solution().twoSum([2, 7, 11, 15], 9))
print(Solution().twoSum([3,2,4], 6))
print(Solution().twoSum([3,3], 6))
print(Solution().twoSum([0,4,3,0], 0))
print(Solution().twoSum([-3,4,3,90], 0))