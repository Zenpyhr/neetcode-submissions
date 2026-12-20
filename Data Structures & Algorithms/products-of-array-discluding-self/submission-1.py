class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # res = [1] * len(nums)
        # prefix = [1] * len(nums)
        # postfix = [1] * len(nums)
        # pre = 1
        # post = 1
        # for i in range(1, len(nums)):
        #     pre *= nums[i - 1]
        #     prefix[i] = pre
            
        # for j in range(len(nums) - 2, -1, -1):
        #     post *= nums[j + 1]
        #     postfix[j] = post
        
        # for k in range(len(nums)):
        #     res[k] = prefix[k] * postfix[k]
        # return res
        res = [1] * len(nums)
        pre = 1
        post = 1
        for i in range(len(nums)):
            res[i] = pre
            pre *= nums[i]
        for j in range(len(nums) - 1, -1, -1):
            res[j] *= post
            post *= nums[j]
        return res



        