class Solution:

    def encode(self, strs: List[str]) -> str:
        sol = []
        for word in strs:
            if word or not word:
                w = f"{len(word)}#{word}"
                sol.append(w)
        return "".join(sol)
    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        else:
            i, j = 0,0 
            sol = []
            while i < len(s) and j < len(s):
                length = []
                while j < len(s) and s[j] != "#":
                    length.append(s[j])
                    j+=1
                length = int("".join(length))
                #skip hastag
                j+=1
                i = j
                word = []
                while j < i + length:
                    word.append(s[j])
                    j+=1
                sol.append("".join(word))
                i = j
        return sol

