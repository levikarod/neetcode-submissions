class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        # they have the same characters
        if not set(s) == set(t):
            return False

        s_map = {}
        for l in s:
            _l = s_map.get(l, 0)
            s_map[l] = _l + 1

        t_map = {}
        for l in s:
            _l = t_map.get(l, 0)
            t_map[l] = _l + 1
    
        # have the same number on each char
        for l, n in s_map.items():
            if t_map[l] != n:
                return False

        return True