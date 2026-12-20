class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # if not nums:
        #     return 0
        # nums.sort()
        # streak = 1
        # res = 0
        # prev = nums[0]
        # for x in nums[1:]:
        #     if x == prev:
        #         continue
        #     elif x == prev + 1:
        #         streak += 1
        #     else:
        #         res = max(res, streak)
        #         streak = 1
        #     prev = x
        # res = max(res, streak)
        # return res
        numSet = set(nums)
        longest = 0

        for x in numSet:
            if (x - 1) not in numSet:
                length = 1
                while (x + length) in numSet:
                    length += 1
                longest = max(length, longest)
        return longest






