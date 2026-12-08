class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        anagram = defaultdict(int)

        for c in s:
            anagram[c] += 1

        for c in t:
            anagram[c] -= 1

        return all(v == 0 for v in anagram.values())

        

        