class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        l = 0 
        r = len(nums)-1


        while l<=r:

            mid = (l+r)//2
            if nums[mid] == target:
                return mid

            if nums[l] <= nums[mid]:
                if nums[l] > target or target > nums[mid]:
                    l = mid+1
                else:
                    r = mid-1
            elif nums[l] > nums[mid]:
                if nums[mid] > target or target > nums[r]:
                    r = mid-1
                else:
                    l=mid+1 
            
        return -1