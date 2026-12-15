class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        map = {}
        for n in nums:
            _n = map.get(n, 0)
            _n +=1
            if _n > 1:
                return True
            map[n] = _n
        return False