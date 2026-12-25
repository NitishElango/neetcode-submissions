class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l,r = 0, 0
        seen = set()
        maxseen = 0
        while r < len(s):
            if s[r] not in seen:
                seen.add(s[r])
                r+=1
                maxseen = max(maxseen, r - l)
            else:
                while s[l] != s[r]:
                    seen.remove(s[l])
                    l += 1
                seen.remove(s[l])
                l+=1
        return maxseen
                