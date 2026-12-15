class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # [3,4,5,6]
        map = {}
        for i, n in enumerate(nums):
            s = target-n
            if s in map:
                return [map[s],i]
            map[n] = i

            
