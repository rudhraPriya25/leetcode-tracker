# Last updated: 12/29/2026, 9:50:38 AM
1class Solution:
2    def majorityElement(self, nums: list[int]) -> int:
3        count = 0
4        candidate = 0
5
6        for num in nums:
7            if count == 0:
8                candidate = num
9
10            if num == candidate:
11                count += 1
12            else:
13                count -= 1
14
15        return candidate