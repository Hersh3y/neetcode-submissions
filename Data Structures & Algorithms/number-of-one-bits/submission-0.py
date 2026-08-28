class Solution:
    def hammingWeight(self, n: int) -> int:
        result = 0
        for i in range(32):
            x = 1 << i
            if n & x > 0:
                result += 1
        return result
