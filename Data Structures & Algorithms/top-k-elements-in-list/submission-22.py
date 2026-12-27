class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = [[] for i in range(len(nums)+1)]
        map = {} # map vals to freq
        for num in nums:
            map[num] = 1+map.get(num, 0)
        for i, j in map.items():
            freq[j].append(i)
        res = []
        for i in range(len(freq)-1, -1, -1):
            for v in freq[i]:
                res.append(v)
                if len(res) == k:
                    return res