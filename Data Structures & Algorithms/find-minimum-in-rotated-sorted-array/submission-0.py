class Solution:
    def findMin(self, nums: List[int]) -> int:

        # [3,4,5,6,1,2] 
        
        # nums[m] = 5
        # if 5 >= first number nums[0]: true take right half
        # false take left half 
        # set pointers to that half
        # repeat calculating the middle,
        # checking against its right side 
        # [3,4,5,6,1,2]
        # [3,4,5,6,7,1,2]
        # m = 
        # 5 >= 3
        # 6,7,1,2
        # 7
        # 7 >= 6
        # 1,2
        # 1
        # 1 <= 2 right?
        # result = m?

        l, r = 0, len(nums)-1

        while l < r:
            m = (l + r) // 2
            print("middle", m)
            if nums[m] > nums[r]:
                l = m + 1
            else:
                r = m
            print(f"l {l}, r {r}")

        return nums[l]