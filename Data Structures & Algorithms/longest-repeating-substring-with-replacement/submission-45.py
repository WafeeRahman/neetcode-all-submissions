class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charC = defaultdict(int)
        l=0
        maxf = 0
        res = 0
        for r in range(len(s)):
            charC[s[r]] += 1
            maxf = max(maxf, charC[s[r]])


            if r-l+1 - maxf <= k:
                res = max(res, r-l+1)
            else:
                while r-l+1 - maxf > k:
                    charC[s[l]] -= 1
                    l+=1
        return res