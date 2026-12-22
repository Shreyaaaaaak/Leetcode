class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:   
        counts = Counter(nums)
        heap = []
        for num,freq in counts.items():
            heapq.heappush(heap,(freq,num))
            if len(heap) > k:
                heapq.heappop(heap)
        
        return [num for freq, num in heap]