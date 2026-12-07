from collections import Counter
class Solution:
    def to_pos(self, c):
        return  ord(c.lower()) - ord('a')
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        freq = [0] * 26
        for i in range(len(s)):
            freq[self.to_pos(s[i])] += 1
            freq[self.to_pos(t[i])] -= 1
        for n in freq:
            if n != 0:
                return False
        return True

