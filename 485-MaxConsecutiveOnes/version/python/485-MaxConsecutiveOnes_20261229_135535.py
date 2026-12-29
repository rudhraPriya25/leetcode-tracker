# Last updated: 12/29/2026, 1:55:35 PM
1class Solution:
2    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
3        count = 0
4        maximum = 0
5
6        for i in nums:
7            if i == 1:
8                count += 1
9            else:
10                count = 0
11
12            if count > maximum:
13                maximum = count
14
15        return maximum