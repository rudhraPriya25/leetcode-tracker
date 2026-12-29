# Last updated: 12/29/2026, 2:08:11 PM
1class Solution:
2    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
3        count = 0
4        maximum = 0
5        for i in nums:
6            if i==1:
7                count +=1
8            else:
9                count = 0
10            if count>maximum:
11                maximum = count
12        return maximum
13                