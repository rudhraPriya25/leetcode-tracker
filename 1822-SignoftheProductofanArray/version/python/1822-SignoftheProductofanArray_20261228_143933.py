# Last updated: 12/28/2026, 2:39:33 PM
1class Solution:
2    def arraySign(self, nums: list[int]) -> int:
3        count = 0
4        for i in nums:
5            if i==0:
6                return 0
7            elif i<0:
8                count += 1
9        if count%2 ==0:
10            return 1
11        else:
12            return -1