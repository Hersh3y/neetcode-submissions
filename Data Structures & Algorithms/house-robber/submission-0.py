class Solution:
    def rob(self, nums: List[int]) -> int:
        a = 0
        b = 0
        for i in nums:
            x = max(i + a, b)
            a = b
            b = x
        return b