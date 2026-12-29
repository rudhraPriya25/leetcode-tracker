# Last updated: 12/29/2026, 2:31:18 PM
1class Solution:
2    def maxArea(self, height: list[int]) -> int:
3        left = 0
4        right = len(height)-1
5        maximum=0
6        while left<right:
7            area = min(height[left],height[right])*(right-left)
8            if area>maximum:
9                maximum = area
10            if height[left]<height[right]:
11                left += 1
12            else:
13                right -= 1
14        return maximum
15        