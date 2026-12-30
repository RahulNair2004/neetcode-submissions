class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        n,m=len(ransomNote),len(magazine)

        freq1={}
        freq2={}
        for char in ransomNote:
            freq1[char] = freq1.get(char,0) + 1
        for char in magazine:
            freq2[char] = freq2.get(char,0) + 1
        for c in freq1:
            if freq2.get(c,0)<freq1[c]:
                return False
        return True 