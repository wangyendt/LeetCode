---
id: "213"
slug: "house-robber-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 46.303242367173254
likes: 1815
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/house-robber-ii/"
leetcode_com_url: "https://leetcode.com/problems/house-robber-ii/"
---

# 213. 打家劫舍 II / House Robber II

## 中文题目

你是一个专业的小偷，计划偷窃沿街的房屋，每间房内都藏有一定的现金。这个地方所有的房屋都 **围成一圈** ，这意味着第一个房屋和最后一个房屋是紧挨着的。同时，相邻的房屋装有相互连通的防盗系统，**如果两间相邻的房屋在同一晚上被小偷闯入，系统会自动报警** 。

给定一个代表每个房屋存放金额的非负整数数组，计算你 **在不触动警报装置的情况下** ，今晚能够偷窃到的最高金额。

**示例 1：**

```
输入：nums = [2,3,2]
输出：3
解释：你不能先偷窃 1 号房屋（金额 = 2），然后偷窃 3 号房屋（金额 = 2）, 因为他们是相邻的。
```

**示例 2：**

```
输入：nums = [1,2,3,1]
输出：4
解释：你可以先偷窃 1 号房屋（金额 = 1），然后偷窃 3 号房屋（金额 = 3）。
     偷窃到的最高金额 = 1 + 3 = 4 。
```

**示例 3：**

```
输入：nums = [1,2,3]
输出：3
```

**提示：**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 1000`

## English Statement

You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed. All houses at this place are **arranged in a circle.** That means the first house is the neighbor of the last one. Meanwhile, adjacent houses have a security system connected, and **it will automatically contact the police if two adjacent houses were broken into on the same night**.

Given an integer array `nums` representing the amount of money of each house, return *the maximum amount of money you can rob tonight **without alerting the police***.

**Example 1:**

```
Input: nums = [2,3,2]
Output: 3
Explanation: You cannot rob house 1 (money = 2) and then rob house 3 (money = 2), because they are adjacent houses.
```

**Example 2:**

```
Input: nums = [1,2,3,1]
Output: 4
Explanation: Rob house 1 (money = 1) and then rob house 3 (money = 3).
Total amount you can rob = 1 + 3 = 4.
```

**Example 3:**

```
Input: nums = [1,2,3]
Output: 3
```

**Constraints:**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 1000`

## Hints

- Since House\[1\] and House\[n\] are adjacent, they cannot be robbed together. Therefore, the problem becomes to rob either House\[1\]-House\[n-1\] or House\[2\]-House\[n\], depending on which choice offers more money. Now the problem has degenerated to the [House Robber](https://leetcode.com/problems/house-robber/description/), which is already been solved.

## Similar Questions

- [打家劫舍](https://leetcode.cn/problems/house-robber/) (Medium)
- [粉刷房子](https://leetcode.cn/problems/paint-house/) (Medium)
- [栅栏涂色](https://leetcode.cn/problems/paint-fence/) (Medium)
- [打家劫舍 III](https://leetcode.cn/problems/house-robber-iii/) (Medium)
- [不含连续1的非负整数](https://leetcode.cn/problems/non-negative-integers-without-consecutive-ones/) (Hard)
- [成本最小路径](https://leetcode.cn/problems/coin-path/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def rob(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int rob(vector<int>& nums) {
        
    }
};
```
