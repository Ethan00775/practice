import statistics
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = dict.fromkeys(nums, 0)
        for i in nums:
            count[i] += 1
        return heapq.nlargest(k, count, key=count.get)