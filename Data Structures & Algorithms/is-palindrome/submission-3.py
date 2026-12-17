class Solution:
    def isPalindrome(self, s: str) -> bool:
        "Was it a car or a cat I saw?"


        "Was it a car or a cat I saw?"
        "wasitacaroracatisaw?"
        #
        # skip all spaces. strip or skip while looping through
        # 97 - 122
        # 65 - 90
        # 48 - 57.

        # remove spaces
        s = s.replace(" ","")
        clean = ""
        
        # length = len(s)
        for l in s:
            if (self.isAlphaNum(l)):
                clean += l.lower()

        # rev = clean[::-1]
        rev = ""
        idx = len(clean)
        
        while idx != 0:
            rev += clean[idx-1]
            idx -= 1

        return rev == clean
            
        
    
        # print(s)
        # print(ord("A"))
        # print(ord("Z"))
        # print(ord("0"))
        # print(ord("9"))

        # option 1

    def isAlphaNum(self, letter):
        return (ord("A") <= ord(letter) <= ord("Z")) or (ord("a") <= ord(letter) <= ord("z")) or (ord("0") <= ord(letter) <= ord("9"))
