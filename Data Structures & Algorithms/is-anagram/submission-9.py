class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        countS = {}
        countT = {}

        for character in s:
            countS[character] = countS.get(character, 0) + 1
        
        for character in t:
            countT[character] = countT.get(character, 0) + 1

        if countS == countT:
            return True
        else:
            return False