class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        count = {}

        buckets = [[] for i in range(len(nums) + 1)]


        for n in nums:
            count[n] = count.get(n,0) + 1
        
        for i, cnt in count.items():
            buckets[cnt].append(i)
        
        result = []

        for i in range(len(buckets)-1, 0, -1):
            for n in buckets[i]:
                result.append(n)
                if len(result) == k:
                    return result
            