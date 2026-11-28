

class Solution:
    def oddString(self, words: List[str]) -> str:
        groups = defaultdict(list)
        for w in words:
            diff = tuple(ord(w[j + 1]) - ord(w[j]) for j in range(len(w) - 1))
            groups[diff].append(w)
        for g in groups.values():
            if len(g) == 1:
                return g[0]
        return ""
