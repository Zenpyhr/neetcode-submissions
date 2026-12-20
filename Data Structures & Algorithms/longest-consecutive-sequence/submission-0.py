class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        nums.sort()
        streak = 1
        res = 0
        prev = nums[0]
        for x in nums[1:]:
            if x == prev:
                continue
            elif x == prev + 1:
                streak += 1
            else:
                res = max(res, streak)
                streak = 1
            prev = x
        res = max(res, streak)
        return res
