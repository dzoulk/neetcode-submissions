class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        edges = {c: set() for w in words for c in w}

        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            min_len = min(len(w1), len(w2))
            if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
                return ""
            for j in range(min_len):
                if w1[j] != w2[j]:
                    edges[w1[j]].add(w2[j])
                    break

        visit = set()
        path = set()
        res = []

        def dfs(c):
            if c in path:
                return True
            if c in visit:
                return False

            path.add(c)
            for nxt in edges[c]:
                if dfs(nxt):
                    return True
            path.remove(c)
            visit.add(c)
            res.append(c)
            return False

        for c in edges:
            if dfs(c):
                return ""

        return "".join(res[::-1])