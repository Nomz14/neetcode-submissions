class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        n = len(nums)

        longest = 0
        
        for i in range(n):
            current = nums[i]
            length = 1

            while current + 1 in nums:

                current += 1
                length += 1

            longest = max(longest, length)

        return longest

