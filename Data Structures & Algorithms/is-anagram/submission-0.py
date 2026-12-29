class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if they are different lens they CANNOT be anagrams
        if (len(s) != len(t)):
            return False
        sChar = {}
        tChar = {}

        for i in range(len(s)):
            sChar[s[i]] = 1 + sChar.get(s[i], 0)
            tChar[t[i]] = 1 + tChar.get(t[i], 0)
        
        for character in sChar:
            if (sChar[character] != tChar.get(character, 0 )):
                return False
        return True