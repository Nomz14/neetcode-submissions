class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        hashS = set(nums)

        longest = 0
        for num in hashS:
            length = 0
            if num - 1 in hashS:
                continue
            while num + length in hashS:
                length += 1

            longest = max(longest, length)

        return longest

        