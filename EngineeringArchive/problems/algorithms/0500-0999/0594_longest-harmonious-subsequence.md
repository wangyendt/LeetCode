---
id: "594"
slug: "longest-harmonious-subsequence"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","counting","sorting","sliding-window"]
ac_rate: 58.74197808308042
likes: 457
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-harmonious-subsequence/"
leetcode_com_url: "https://leetcode.com/problems/longest-harmonious-subsequence/"
---

# 594. 最长和谐子序列 / Longest Harmonious Subsequence

## 中文题目

和谐数组是指一个数组里元素的最大值和最小值之间的差别 **正好是 `1`** 。

给你一个整数数组 `nums` ，请你在所有可能的 子序列 中找到最长的和谐子序列的长度。

数组的 **子序列** 是一个由数组派生出来的序列，它可以通过删除一些元素或不删除元素、且不改变其余元素的顺序而得到。

**示例 1：**

**输入：**nums = \[1,3,2,2,5,2,3,7\]

**输出：**5

**解释：**

最长和谐子序列是 `[3,2,2,2,3]`。

**示例 2：**

**输入：**nums = \[1,2,3,4\]

**输出：**2

**解释：**

最长和谐子序列是 `[1,2]`，`[2,3]` 和 `[3,4]`，长度都为 2。

**示例 3：**

**输入：**nums = \[1,1,1,1\]

**输出：**0

**解释：**

不存在和谐子序列。

**提示：**

- `1 <= nums.length <= 2 * 104`
- `-109 <= nums[i] <= 109`

## English Statement

We define a harmonious array as an array where the difference between its maximum value and its minimum value is **exactly** `1`.

Given an integer array `nums`, return the length of its longest harmonious subsequence among all its possible subsequences.

**Example 1:**

**Input:** nums = \[1,3,2,2,5,2,3,7\]

**Output:** 5

**Explanation:**

The longest harmonious subsequence is `[3,2,2,2,3]`.

**Example 2:**

**Input:** nums = \[1,2,3,4\]

**Output:** 2

**Explanation:**

The longest harmonious subsequences are `[1,2]`, `[2,3]`, and `[3,4]`, all of which have a length of 2.

**Example 3:**

**Input:** nums = \[1,1,1,1\]

**Output:** 0

**Explanation:**

No harmonic subsequence exists.

**Constraints:**

- `1 <= nums.length <= 2 * 104`
- `-109 <= nums[i] <= 109`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findLHS(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findLHS(vector<int>& nums) {
        
    }
};
```
