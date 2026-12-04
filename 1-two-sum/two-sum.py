class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashmap = {}

        for num in range(len(nums)):
            value = target - nums[num]
            if value in hashmap:
                return [hashmap[value], num]
            else:
                hashmap[nums[num]] = num
            