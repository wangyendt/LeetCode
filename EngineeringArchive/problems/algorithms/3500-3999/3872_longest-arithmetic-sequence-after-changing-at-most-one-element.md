---
id: "3872"
slug: "longest-arithmetic-sequence-after-changing-at-most-one-element"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","enumeration"]
ac_rate: 27.710008317161076
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/"
leetcode_com_url: "https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/"
---

# 3872. 替换最多一个元素后的最长等差子数组 / Longest Arithmetic Sequence After Changing At Most One Element

## 中文题目

给你一个整数数组 `nums`。

如果子数组中相邻元素的差值是一个常数，那么这个子数组被称为 **等差子数组**。

你可以将 `nums` 中的 **最多 一个**元素替换为任意一个 **整数**。然后，从 `nums` 中选择一个等差子数组。

返回一个整数，该整数表示你可以选择的 **最长** 等差子数组的长度。

**子数组** 是数组中一段连续的元素序列。

**示例 1：**

**输入：** nums = \[9,7,5,10,1\]

**输出：** 5

**解释：**

- 将 `nums[3] = 10` 替换为 3，数组变为 `[9, 7, 5, 3, 1]`。
- 选择子数组 `[9, 7, 5, 3, 1]`，它是等差数组，相邻元素的公差为 -2。

**示例 2：**

**输入：** nums = \[1,2,6,7\]

**输出：** 3

**解释：**

- 将 `nums[0] = 1` 替换为 -2，数组变为 `[-2, 2, 6, 7]`。
- 选择子数组 `[-2, 2, 6, 7]`，它是等差数组，相邻元素的公差为 4。

**提示：**

- `4 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

A subarray is **arithmetic** if the difference between consecutive elements in the subarray is constant.

You can replace **at most one** element in `nums` with any **integer**. Then, you select an arithmetic subarray from `nums`.

Return an integer denoting the **maximum** length of the arithmetic subarray you can select.

**Example 1:**

**Input:** nums = \[9,7,5,10,1\]

**Output:** 5

**Explanation:**

- Replace `nums[3] = 10` with 3. The array becomes `[9, 7, 5, 3, 1]`.
- Select the subarray `[9, 7, 5, 3, 1]`, which is arithmetic because consecutive elements have a common difference of -2.

**Example 2:**

**Input:** nums = \[1,2,6,7\]

**Output:** 3

**Explanation:**

- Replace `nums[0] = 1` with -2. The array becomes `[-2, 2, 6, 7]`.
- Select the subarray `[-2, 2, 6, 7]`, which is arithmetic because consecutive elements have a common difference of 4.

**Constraints:**

- `4 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Hints

- Precompute `L[i]` = length of longest arithmetic subarray ending at `i` using fixed differences.
- Precompute `R[i]` = length of longest arithmetic subarray starting at `i`.
- For each index `i` as the replaced element, check if neighbors allow a common difference `d = (nums[i+1] - nums[i-1]) / 2` and combine `L[i-1]` and `R[i+1]`.
- Also consider extending only left or only right, and take the maximum over all positions.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestArithmetic(vector<int>& nums) {
        
    }
};
```
