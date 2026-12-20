from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        s = defaultdict(list)

        for str in strs:
            s["".join(sorted(str))].append(str)

        final = []

        for k,v in s.items():
            final.append(v)

        return final

         