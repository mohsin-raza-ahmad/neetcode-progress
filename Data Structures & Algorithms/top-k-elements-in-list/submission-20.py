class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for i in range(len(nums)+1)]
        map = {} # map elements to their frequencies
        for num in nums:
            map[num] = 1 + map.get(num, 0)
        for v,f in map.items():
            freq[f].append(v)
        res = []
        for i in range(len(freq)-1, -1, -1):
            for v in freq[i]:
                res.append(v)
                if len(res) == k:
                    return res