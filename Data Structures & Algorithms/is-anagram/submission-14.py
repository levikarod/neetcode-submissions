class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # same number of characters
        # same characters in them
        # Both have each character the same number of times.
        
        # sort them and check which ones are not the same
        # if not the same, false.
        
        return sorted(list(s)) == sorted(list(t))
        

