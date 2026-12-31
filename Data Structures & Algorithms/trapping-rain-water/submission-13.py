class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height) == 0 or len(height) == 1:
            return 0
        sum = 0
        l = 0
        r = len(height)-1
        lmax = height[l]
        rmax = height[r]
        while l < r:
            if lmax< rmax:
                l+=1
                lmax = max(lmax, height[l])
                sum += lmax-height[l]
            else:
                r-=1
                rmax = max(rmax, height[r])
                sum += rmax-height[r]
        return sum
