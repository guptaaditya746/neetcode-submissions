class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        if s == "":
            return True

        # letter -> all its indexes in t
        t_map = {}
        for i, val in enumerate(t):
            if val not in t_map:
                t_map[val] = []
            t_map[val].append(i)

        prev = -1  # index of the last match in t
        for val in s:
            found = False
            for idx in t_map.get(val, []):
                if idx > prev:      # earliest legal index
                    prev = idx
                    found = True
                    break
            if not found:
                return False

        return True