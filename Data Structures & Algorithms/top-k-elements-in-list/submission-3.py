class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap = []
        dict1 = dict()
        for n in nums:
            if n not in dict1:
                dict1[n] = 0
            dict1[n] += 1
        for key, val in dict1.items():
            heapq.heappush(heap, [-val, key])

        ans = []
        for _ in range(k):
            ans.append(heapq.heappop(heap)[1])
        return ans
            