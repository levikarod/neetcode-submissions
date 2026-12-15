class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # same number of characters
        # same characters in them
        # Both have each character the same number of times.
        
        # sort them and check which ones are not the same
        # if not the same, false.
        # print(sorted(list(s)))
        # print(list(t).sort())
        return sorted(list(s)) == sorted(list(t))
        

