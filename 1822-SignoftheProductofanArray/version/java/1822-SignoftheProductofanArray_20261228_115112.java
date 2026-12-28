// Last updated: 12/28/2026, 11:51:12 AM
1
2class Solution {
3    public int arraySign(int[] nums) {
4        int product = 1;
5
6        for (int i = 0; i < nums.length; i++) {
7            if (nums[i] == 0) {
8                return 0;
9            }
10            if (nums[i] < 0) {
11                product = product * -1;
12            }
13        }
14
15        return product;
16    }
17}
18