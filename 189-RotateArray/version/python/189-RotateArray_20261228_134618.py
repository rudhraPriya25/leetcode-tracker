# Last updated: 12/28/2026, 1:46:18 PM
1class Solution:
2    def rotate(self, nums: List[int], k: int) -> None:
3        n = len(nums)
4        k = k % n
5        nums[:] = nums[-k:] + nums[:-k]