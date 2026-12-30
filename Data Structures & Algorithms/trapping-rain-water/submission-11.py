class Solution:
    def trap(self, height: List[int]) -> int:
        if len(height) == 0:
            return 0
        lmax = height[0]
        rmax = height[-1]
        total = 0
        l = 0
        r = len(height)-1
        while l < r:
            if lmax < rmax:
                l+=1
                lmax = max(lmax, height[l])
                total += lmax-height[l]
            else:
                r-=1
                rmax = max(rmax, height[r])
                total += rmax-height[r]
        return total