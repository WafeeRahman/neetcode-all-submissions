class Solution:
    def minWindow(self, s: str, t: str) -> str:
        
        countS = defaultdict(int)
        countT = defaultdict(int)

        for char in t:
            countT[char] += 1
        have = 0
        need = len(countT)
        l = 0
        res = float('inf')
        for r in range(len(s)):
            countS[s[r]] += 1

            if s[r] in countT and countT[s[r]] == countS[s[r]]:
                have += 1

            while have == need:
                if r-l+1 <= res:
                    res = r-l+1 
                    retnPar = (l,r)
                countS[s[l]] -=1
                if s[l] in countT and countT[s[l]]-1 == countS[s[l]]:
                    have -=1
                l+=1
        if res != float('inf'):
            return s[retnPar[0]:retnPar[1]+1]
        return ""

