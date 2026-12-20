class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}

        for n in nums:
            if n in d:
                d[n] += 1
            else:
                d[n] = 1

        final = []
        for _ in range(k):
            max_item = max(d.items(), key = lambda item:item[1])
            final.append(max_item[0])
            del d[max_item[0]]

        return final