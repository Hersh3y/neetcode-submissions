class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            hashmap[nums[i]] = i
        for i in range(len(nums)):
            othernum = target - nums[i]
            if othernum in hashmap and hashmap[othernum] != i:
                return [i, hashmap[othernum]]