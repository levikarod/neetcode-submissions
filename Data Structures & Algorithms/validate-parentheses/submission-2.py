class Solution:
    def isValid(self, s: str) -> bool:
        # "([{}])" #"(){}[]"
        # if open: add to tocheck
        # if close and closes previous: remove from tocheck
        # else False
        # at the end we should have toCheck empty to know is valid
        toCheck = []
        closeToOpen = {
            ')':'(', 
            '}':'{',
            ']':'['}
        for char in s:
            if toCheck and char in closeToOpen:
                if toCheck[-1] == closeToOpen[char]:
                    toCheck.pop()
                else:
                    return False
            else:
                toCheck.append(char)
        
        return True if not toCheck else False