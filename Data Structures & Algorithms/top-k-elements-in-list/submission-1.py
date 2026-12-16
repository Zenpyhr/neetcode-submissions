class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # cnt = defaultdict(int)
        # for num in nums:
        #     cnt[num] += 1
        # ordered = sorted(cnt, key = cnt.get, reverse = True)
        # return ordered[:k]

        cnt = defaultdict(int)
        freq = [[] for i in range(len(nums) + 1)]
        for num in nums:
            cnt[num] += 1
        for number, n in cnt.items():
            freq[n].append(number)
        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res


        