class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sol = dict()
        for i in range(len(strs)):
            s_i = "".join(sorted(strs[i]))
            if s_i in sol:
                sol[s_i].append(strs[i])
            else:
                sol[s_i] = [strs[i]]
        return list(sol.values())