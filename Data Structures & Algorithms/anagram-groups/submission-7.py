class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        retn = defaultdict(list)
        for string in strs:
            charCount = [0] * 26
            for i in range(len(string)):
                charCount[ord(string[i])-ord('a')]+=1
            retn[tuple(charCount)].append(string)
        return [val for val in retn.values()]