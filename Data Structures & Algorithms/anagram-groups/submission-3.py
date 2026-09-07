class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        anaList = defaultdict(list)

        for word in strs:

            count = [0] * 26

            for c in word:
                count[ord(c) - ord('a')] += 1

            anaList[tuple(count)].append(word)

        return list(anaList.values())
