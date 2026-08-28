class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        unique = set(nums)
        freq = {}
        for i in unique:
            if i - 1 not in unique:
                freq[i] = 1
        for k in freq.keys():
            count = k
            while count + 1 in unique:
                freq[k] += 1
                count += 1
        return max(freq.values())
