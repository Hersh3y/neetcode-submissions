class Solution:
    def findMin(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        result = float('inf')
        l = 0
        r = len(nums) - 1
        while l < r:
            m = (r + l) // 2
            if nums[l] > nums[m]:
                result = min(result, nums[m])
                r = m
            elif nums[l] < nums[m]:
                result = min(result, nums[l])
                l = m
            elif nums[m] < nums[r]:
                result = min(result, nums[m])
                r = m
            elif nums[m] > nums[r]:
                result = min(result, nums[r])
                l = m + 1

        return result