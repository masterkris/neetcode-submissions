class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # hashmap to keep track of frequencies of each num
        # min-heap to return k most frequent -> when we exceed size k, we pop from the min. frequency numbers
        # leaving us with the k most frequent
        # Time: O(n log k)
        # Space: O(n)


        count = {}

        for num in nums:
            count[num] = 1 + count.get(num, 0)

        min_heap = []

        for num in count:
            heapq.heappush(min_heap, [count[num], num])

            if len(min_heap) > k:
                heapq.heappop(min_heap)
        
        res = []

        for i in range(k):
            res.append(heapq.heappop(min_heap)[1])
        
        return res


        