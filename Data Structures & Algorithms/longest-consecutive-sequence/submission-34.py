class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        occured = set(nums)
        cur=0
        res = 0
        for num in nums:
            if num-1 not in occured:
                cur=0
                while num in occured:
                    num+=1
                    cur+=1
                res = max(res,cur)
        return res