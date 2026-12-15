class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # basic frequency Dictionary like before
        counts = {}
        for num in nums:
            counts[num] = counts.get(num, 0) + 1

        # groups numbers based on frequency so the value is a list of those nums
        # buckets is a list of lists
        buckets = [[] for _ in range(len(nums) + 1)]
        #num is key cnt is value which is frequency remember
        for num, cnt in counts.items():
            buckets[cnt].append(num)
        
        res = []
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res