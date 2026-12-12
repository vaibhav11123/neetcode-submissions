class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map={}
        for i, o in enumerate(nums):
            diff = target- o
            if diff in map: return [map[diff],i]
            map[o]=i

