class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        occured = set()
        longest = 0
        l = 0
        
        for r in range(len(s)):
            while s[r] in occured:
                occured.remove(s[l])
                l+=1
            
            occured.add(s[r])
            longest = max(longest, r-l+1)
        return longest