class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen= {
             ')':'(','}':'{',']':'['
        }
        checks = []
        for char in s:
            if checks and char in closeToOpen:
                if checks[-1] == closeToOpen[char]:
                    checks.pop()
                else:
                    return False
            else:
                checks.append(char)

        return not checks