---
id: "3840"
slug: "house-robber-v"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 62.24196498562843
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/house-robber-v/"
leetcode_com_url: "https://leetcode.com/problems/house-robber-v/"
---

# 3840. 打家劫舍 V / House Robber V

## 中文题目

你是一名专业小偷，计划偷窃沿街的房屋。每间房屋都藏有一定的现金，并由带有颜色代码的安全系统保护。

给你两个长度为 `n` 的整数数组 `nums` 和 `colors`，其中 `nums[i]` 是第 `i` 间房屋中的金额，而 `colors[i]` 是该房屋的颜色代码。

如果两间 **相邻** 的房屋具有 **相同** 的颜色代码，则你 **不能同时偷窃** 它们。

返回你能偷窃到的 **最大** 金额。

**示例 1：**

**输入：** nums = \[1,4,3,5\], colors = \[1,1,2,2\]

**输出：** 9

**解释：**

- 选择第 `i = 1` 间房屋（金额为 4）和第 `i = 3` 间房屋（金额为 5），因为它们不相邻。
- 因此，偷窃的总金额为 `4 + 5 = 9`。

**示例 2：**

**输入：** nums = \[3,1,2,4\], colors = \[2,3,2,2\]

**输出：** 8

**解释：**

- 选择第 `i = 0` 间房屋（金额为 3）、第 `i = 1` 间房屋（金额为 1）和第 `i = 3` 间房屋（金额为 4）。
- 此选择是合法的，因为第 `i = 0` 和 `i = 1` 间房屋颜色不同，且第 `i = 3` 与 `i = 1` 不相邻。
- 因此，偷窃的总金额为 `3 + 1 + 4 = 8`。

**示例 3：**

**输入：** nums = \[10,1,3,9\], colors = \[1,1,1,2\]

**输出：** 22

**解释：**

- 选择第 `i = 0` 间房屋（金额为 10）、第 `i = 2` 间房屋（金额为 3）和第 `i = 3` 间房屋（金额为 9）。
- 此选择是合法的，因为第 `i = 0` 和 `i = 2` 间房屋不相邻，且第 `i = 2` 和 `i = 3` 间房屋颜色不同。
- 因此，偷窃的总金额为 `10 + 3 + 9 = 22`。

**提示：**

- `1 <= n == nums.length == colors.length <= 105`
- `1 <= nums[i], colors[i] <= 105`

## English Statement

You are a professional robber planning to rob houses along a street. Each house has a certain amount of money stashed and is protected by a security system with a color code.

You are given two integer arrays `nums` and `colors`, both of length `n`, where `nums[i]` is the amount of money in the `ith` house and `colors[i]` is the color code of that house.

You **cannot rob two adjacent** houses if they share the **same color** code.

Return the **maximum** amount of money you can rob.

**Example 1:**

**Input:** nums = \[1,4,3,5\], colors = \[1,1,2,2\]

**Output:** 9

**Explanation:**

- Choose houses `i = 1` with `nums[1] = 4` and `i = 3` with `nums[3] = 5` because they are non-adjacent.
- Thus, the total amount robbed is `4 + 5 = 9`.

**Example 2:**

**Input:** nums = \[3,1,2,4\], colors = \[2,3,2,2\]

**Output:** 8

**Explanation:**

- Choose houses `i = 0` with `nums[0] = 3`, `i = 1` with `nums[1] = 1`, and `i = 3` with `nums[3] = 4`.
- This selection is valid because houses `i = 0` and `i = 1` have different colors, and house `i = 3` is non-adjacent to `i = 1`.
- Thus, the total amount robbed is `3 + 1 + 4 = 8`.

**Example 3:**

**Input:** nums = \[10,1,3,9\], colors = \[1,1,1,2\]

**Output:** 22

**Explanation:**

- Choose houses `i = 0` with `nums[0] = 10`, `i = 2` with `nums[2] = 3`, and `i = 3` with `nums[3] = 9`.
- This selection is valid because houses `i = 0` and `i = 2` are non-adjacent, and houses `i = 2` and `i = 3` have different colors.
- Thus, the total amount robbed is `10 + 3 + 9 = 22`.

**Constraints:**

- `1 <= n == nums.length == colors.length <= 105`
- `1 <= nums[i], colors[i] <= 105`

## Hints

- Use dynamic programming
- Let `dp[i]` be the maximum money robbable considering houses up to index `i`
- Initialize `dp[i]` with `nums[i]`, then compare with skipping the house: `dp[i - 1]`
- If `colors[i] != colors[i - 1]`, allow taking adjacent house: `nums[i] + dp[i - 1]`
- Always allow non-adjacent take: `nums[i] + dp[i - 2]`
- Answer is `dp[n - 1]`

## Similar Questions

- [打家劫舍](https://leetcode.cn/problems/house-robber/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def rob(self, nums: List[int], colors: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long rob(vector<int>& nums, vector<int>& colors) {
        
    }
};
```
