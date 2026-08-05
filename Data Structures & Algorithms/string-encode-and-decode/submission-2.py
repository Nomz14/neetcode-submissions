class Solution:

    def encode(self, strs: List[str]) -> str:
        
        result = ""

        for w in strs:

            result += str(len(w)) + "#" + w

        return result

    def decode(self, s: str) -> List[str]:

        res = []

        i = 0

        while i < len(s):

            j = i

            while s[j] != '#':
                j += 1

            length = int(s[i:j])

            i = j + 1

            j = i + length

            res.append(s[i:j])

            i = j

        return res

