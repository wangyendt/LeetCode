---
id: "4136"
slug: "minimum-operations-to-make-array-palindromic"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 50.83166999334664
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-array-palindromic/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-array-palindromic/"
---

# 4136. 使数组变为回文数组的最少操作次数 / Minimum Operations to Make Array Palindromic

## 中文题目

给你一个整数数组 `nums`。

你可以执行下述操作 **任意** 次（包括零次）：

- 选择两个整数 `x` 和 `y`，将 `nums` 中所有值为 `x` 的元素替换为 `y`。

返回将 `nums` 变成 **回文数组** 所需的 **最少**操作次数。

如果一个数组从左到右和从右到左读取的结果相同，则称它为 **回文数组**。

**示例 1：**

**输入：** nums = \[1,2,3,3,1,4\]

**输出：** 2

**解释：**

以下是一种将 `nums` 变成回文数组的操作序列：

- 选择 `x = 1` 和 `y = 4`，将 `nums` 变为 `[4, 2, 3, 3, 4, 4]`。
- 选择 `x = 2` 和 `y = 4`，将 `nums` 变为 `[4, 4, 3, 3, 4, 4]`，这是一个回文数组。

**示例 2：**

**输入：** nums = \[1,2,3,4,5\]

**输出：** 2

**解释：**

以下是一种将 `nums` 变成回文数组的操作序列：

- 选择 `x = 1` 和 `y = 5`，将 `nums` 变为 `[5, 2, 3, 4, 5]`。
- 选择 `x = 4` 和 `y = 2`，将 `nums` 变为 `[5, 2, 3, 2, 5]`，这是一个回文数组。

**示例 3：**

**输入：** nums = \[3,4,3\]

**输出：** 0

**解释：**

`nums` 已经是一个回文数组。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

You may perform the following operation **any** number of times, including zero times:

- Choose two integers `x` and `y`, and replace every occurrence of `x` in `nums` with `y`.

Return the **minimum** number of operations required to transform `nums` into a **palindromic array**.

**Example 1:**

**Input:** nums = \[1,2,3,3,1,4\]

**Output:** 2

**Explanation:**

One sequence of operations to transform `nums` into a palindromic array is:

- Choose `x = 1` and `y = 4` to transform `nums` into `[4, 2, 3, 3, 4, 4]`.
- Choose `x = 2` and `y = 4` to transform `nums` into `[4, 4, 3, 3, 4, 4]`, which is a palindromic array.

**Example 2:**

**Input:** nums = \[1,2,3,4,5\]

**Output:** 2

**Explanation:**

One sequence of operations to transform `nums` into a palindromic array is:

- Choose `x = 1` and `y = 5` to transform `nums` into `[5, 2, 3, 4, 5]`.
- Choose `x = 4` and `y = 2` to transform `nums` into `[5, 2, 3, 2, 5]`, which is a palindromic array.

**Example 3:**

**Input:** nums = \[3,4,3\]

**Output:** 0

**Explanation:**

`nums` is already a palindromic array.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Every pair nums\[i\] and nums\[n - 1 - i\] must eventually become equal. Also, equal values always remain equal because each operation replaces every occurrence.
- Build a graph whose vertices are the distinct values in nums. Connect the two values in each mirrored pair.
- All values in a connected component must become equal. A component containing k distinct values requires exactly k - 1 operations.
- Count the connected components using DFS, BFS, or DSU. The answer is the number of distinct values minus the number of connected components.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums) {
        
    }
};
```
