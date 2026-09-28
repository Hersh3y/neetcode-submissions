class Solution:
    def climbStairs(self, n: int) -> int:
        curr = 1
        prev = 1
        for i in range(1, n):
            next_num = curr + prev
            prev = curr
            curr = next_num
        return curr
