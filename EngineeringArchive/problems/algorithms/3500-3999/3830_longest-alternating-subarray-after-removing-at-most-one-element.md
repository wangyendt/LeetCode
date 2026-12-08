---
id: "3830"
slug: "longest-alternating-subarray-after-removing-at-most-one-element"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","enumeration"]
ac_rate: 55.086436170212764
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-alternating-subarray-after-removing-at-most-one-element/"
leetcode_com_url: "https://leetcode.com/problems/longest-alternating-subarray-after-removing-at-most-one-element/"
---

# 3830. 移除至多一个元素后的最长交替子数组 / Longest Alternating Subarray After Removing At Most One Element

## 中文题目

给你一个整数数组`nums`。

如果一个子数组`nums[l..r]`满足以下条件之一，则称其为 **交替子数组**：

- `nums[l] < nums[l + 1] > nums[l + 2] < nums[l + 3] > ...`
- `nums[l] > nums[l + 1] < nums[l + 2] > nums[l + 3] < ...`

换句话说，如果我们比较子数组中的相邻元素，这些比较在**严格大于**和**严格小于**之间交替进行，则该子数组是交替的。

你可以从数组`nums`中**最多移除一个**元素。然后，你需要从`nums`中选择一个交替子数组。

返回一个整数，表示你可以选择的**最长**交替子数组的长度。

**子数组** 是数组中连续的一段元素。

长度为 1 的子数组被认为是交替的。

**示例 1：**

**输入：** nums = \[2,1,3,2\]

**输出：** 4

**解释：**

- 选择不移除任何元素。
- 选择整个数组`[2, 1, 3, 2]`，这是交替的，因为`2 > 1 < 3 > 2`。

**示例 2：**

**输入：** nums = \[3,2,1,2,3,2,1\]

**输出：** 4

**解释：**

- 选择移除`nums[3]`，即`[3, 2, 1, 2, 3, 2, 1]`，数组变为`[3, 2, 1, 3, 2, 1]`。
- 选择子数组`[3, 2, 1, 3, 2, 1]`。

**示例 3：**

**输入：** nums = \[100000,100000\]

**输出：** 1

**解释：**

- 选择不移除任何元素。
- 选择子数组`[100000, 100000]`。

**提示：**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

A subarray `nums[l..r]` is **alternating** if one of the following holds:

- `nums[l] < nums[l + 1] > nums[l + 2] < nums[l + 3] > ...`
- `nums[l] > nums[l + 1] < nums[l + 2] > nums[l + 3] < ...`

In other words, if we compare adjacent elements in the subarray, then the comparisons alternate between **strictly** greater and **strictly** smaller.

You can remove **at most one** element from `nums`. Then, you select an alternating subarray from `nums`.

Return an integer denoting the **maximum** **length** of the alternating subarray you can select.

A subarray of length 1 is considered alternating.

**Example 1:**

**Input:** nums = \[2,1,3,2\]

**Output:** 4

**Explanation:**

- Choose not to remove elements.
- Select the entire array `[2, 1, 3, 2]`, which is alternating because `2 > 1 < 3 > 2`.

**Example 2:**

**Input:** nums = \[3,2,1,2,3,2,1\]

**Output:** 4

**Explanation:**

- Choose to remove `nums[3]` i.e., `[3, 2, 1, 2, 3, 2, 1]`. The array becomes `[3, 2, 1, 3, 2, 1]`.
- Select the subarray `[3, 2, 1, 3, 2, 1]`.

**Example 3:**

**Input:** nums = \[100000,100000\]

**Output:** 1

**Explanation:**

- Choose not to remove elements.
- Select the subarray `[100000, 100000]`.

**Constraints:**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Hints

- Define `left[i][d]` as the maximum length of an alternating subarray ending at index `i`, where `d = 0` means the last comparison is `<` and `d = 1` means the last comparison is `>`. Define `right[i][d]` similarly for subarrays starting at `i`.
- Fill `left` from left to right and `right` from right to left; if adjacent values are equal, the alternating chain must restart since `==` is invalid.
- Try removing each index `r`: if `nums[r - 1] < nums[r + 1]`, the two sides can connect with pattern `< >`, giving length `left[r - 1][0] + right[r + 1][1]`; if `nums[r - 1] > nums[r + 1]`, connect with pattern `> <`, giving `left[r - 1][1] + right[r + 1][0]`.
- Also consider not removing any element by taking the maximum value over all `left[i][d]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestAlternating(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestAlternating(vector<int>& nums) {
        
    }
};
```
