class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # nums[i] + nums[j] == target
        # i != j
        # Option 1
        # [3,4,5,6]
        # 3
        # [4,5,6]
        # 4
        # [5,6]
        # 5
        # [6]

        for i_idx, i in enumerate(nums):
            for j_idx, j in enumerate(nums):
                if i + j == target and i_idx != j_idx:
                    return [i_idx,j_idx]

        