class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        pre_val = 1
        for i in range(len(nums)):
            res[i] = pre_val
            pre_val *= nums[i]
        post_val = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= post_val
            post_val *= nums[i]
        return res