class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        occured = set()
        for i in range(len(nums)):
            if nums[i] in occured:
                return True
            else:
                occured.add(nums[i])
        return False