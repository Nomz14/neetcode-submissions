class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = {}

        for num in nums:
            hashMap[num] = hashMap.get(num, 0) + 1
        
        # only once after counting
        sorted_items = sorted(hashMap.items(), key=lambda x: x[1], reverse=True)

        top_k = []
        for key, value in sorted_items[:k]:
            top_k.append(key)
        
        return top_k


        