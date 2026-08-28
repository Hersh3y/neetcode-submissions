class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i in range(len(nums)):
            hashmap[nums[i]] = i
        for i in range(len(nums)):
            other = target - nums[i]
            if other in hashmap and hashmap[other] != i:
                return [i, hashmap[other]]