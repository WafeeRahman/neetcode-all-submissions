class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqCount = {}
        for i in range(len(nums)):
            freqCount[nums[i]] = freqCount.get(nums[i], 0) + 1

        buckets = [[] for i in range(len(nums) + 1)] 
        for key, v in freqCount.items():
            buckets[v].append(key)
        res = []
        for i in range(len(buckets)-1, -1, -1):
            if len(res) == k:
                return res
            for j in range(len(buckets[i])-1,-1,-1):
                res.append(buckets[i][j])
                print(res, len(res), k)
                    
                    
        return res
        