class Solution:
    def trap(self, height: List[int]) -> int:
        
        l_wall = r_wall = 0
        n = len(height)
        leftmax = [0]*n
        rightmax = [0]*n

        for i in range(n):
            j = -i-1

            leftmax[i] = l_wall
            rightmax[j] = r_wall

            l_wall = max(l_wall,height[i])
            r_wall = max(r_wall,height[j])
        summ = 0
        for i in range(n):

            water = min(leftmax[i],rightmax[i])
            summ += max(0,water-height[i])

        return summ
