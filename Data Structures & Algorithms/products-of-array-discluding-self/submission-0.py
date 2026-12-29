class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        prefix = [1] * (len(nums))
        track = 1
        for i in range(1, len(nums)):
            track *= nums[i-1]
            prefix[i] = track

        suffix = [1] * (len(nums))
        track = 1
        for i in range(len(nums) - 2, -1, -1):
            track *= nums[i+1]
            suffix[i] = track

        result = [1] * (len(nums))
        for i in range(len(prefix)):
            result[i] = prefix[i] * suffix[i]

        return result