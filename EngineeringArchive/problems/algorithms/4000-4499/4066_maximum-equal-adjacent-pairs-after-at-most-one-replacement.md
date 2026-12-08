---
id: "4066"
slug: "maximum-equal-adjacent-pairs-after-at-most-one-replacement"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 44.20028818443804
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-equal-adjacent-pairs-after-at-most-one-replacement/"
leetcode_com_url: "https://leetcode.com/problems/maximum-equal-adjacent-pairs-after-at-most-one-replacement/"
---

# 4066. 至多一次替换后的最大相邻相等元素对数 / Maximum Equal Adjacent Pairs After at Most One Replacement

## 中文题目

给你一个 **下标从 1 开始** 的整数数组 `nums`。

你可以选择两个 **不同** 的值 `x` 和 `y`，并 **最多** 执行一次以下操作：

- 将 `nums` 中所有值为 `x` 的元素替换为 `y`。

返回执行操作后，相邻且相等的元素对数量的 **最大值** 。

**示例 1：**

**输入：** nums = \[1,2,3,2\]

**输出：** 2

**解释：**

- 一种最优方案是选择 `x = 3` 和 `y = 2`。
- 得到的数组为 `[1, 2, 2, 2]`。
- 有 2 对相邻且相等的元素：`(nums[2], nums[3])` 和 `(nums[3], nums[4])`。
- 因此，答案为 2。

**示例 2：**

**输入：** nums = \[1,2,1,2,1\]

**输出：** 4

**解释：**

- 一种最优方案是选择 `x = 1` 和 `y = 2`。
- 得到的数组为 `[2, 2, 2, 2, 2]`。
- 有 4 对相邻且相等的元素：`(nums[1], nums[2])`、`(nums[2], nums[3])`、`(nums[3], nums[4])` 和 `(nums[4], nums[5])`。
- 因此，答案为 4。

**示例 3：**

**输入：** nums = \[1,1,1\]

**输出：** 2

**解释：**

- 一种最优方案是不执行任何操作。
- 因此，得到的数组仍为 `[1, 1, 1]`。
- 有 2 对相邻且相等的元素：`(nums[1], nums[2])` 和 `(nums[2], nums[3])`。
- 因此，答案为 2。

**提示：**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given a **1-indexed** integer array `nums`.

You can choose two **distinct** values `x` and `y` and perform the following operation **at most** once:

- Replace every occurrence of `x` in `nums` with `y`.

Return the **maximum** possible number of pairs of adjacent elements that are equal after performing the operation.

**Example 1:**

**Input:** nums = \[1,2,3,2\]

**Output:** 2

**Explanation:**

- One optimal solution is to choose `x = 3` and `y = 2`.
- The resulting array is `[1, 2, 2, 2]`.
- There are 2 pairs of adjacent elements that are equal: `(nums[2], nums[3])` and `(nums[3], nums[4])`.
- Therefore, the answer is 2.

**Example 2:**

**Input:** nums = \[1,2,1,2,1\]

**Output:** 4

**Explanation:**

- One optimal solution is to choose `x = 1` and `y = 2`.
- The resulting array is `[2, 2, 2, 2, 2]`.
- There are 4 pairs of adjacent elements that are equal: `(nums[1], nums[2])`, `(nums[2], nums[3])`, `(nums[3], nums[4])`, and `(nums[4], nums[5])`.
- Therefore, the answer is 4.

**Example 3:**

**Input:** nums = \[1,1,1\]

**Output:** 2

**Explanation:**

- One optimal solution is to perform no operation.
- Thus, the resulting array is `[1, 1, 1]`.
- There are 2 pairs of adjacent elements that are equal: `(nums[1], nums[2])` and `(nums[2], nums[3])`.
- Therefore, the answer is 2.

**Constraints:**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Replacing every `x` with `y` preserves every pair of adjacent elements that was already equal.
- An unequal adjacent pair becomes equal exactly when its two values are `x` and `y`, in either order. Count these unordered pairs and add the largest count to the number of already equal adjacent pairs.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxEqualAdjacentPairs(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxEqualAdjacentPairs(vector<int>& nums) {
        
    }
};
```
