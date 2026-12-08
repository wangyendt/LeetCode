---
id: "3489"
slug: "zero-array-transformation-iv"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 51.35779347918618
likes: 28
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/zero-array-transformation-iv/"
leetcode_com_url: "https://leetcode.com/problems/zero-array-transformation-iv/"
---

# 3489. 零数组变换 IV / Zero Array Transformation IV

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个二维数组 `queries` ，其中 `queries[i] = [li, ri, vali]`。

每个 `queries[i]` 表示以下操作在 `nums` 上执行：

- 从数组 `nums` 中选择范围 `[li, ri]` 内的一个下标子集。
- 将每个选中下标处的值减去 **正好** `vali`。

**零数组** 是指所有元素都等于 0 的数组。

返回使得经过前 `k` 个查询（按顺序执行）后，`nums` 转变为 **零数组** 的最小可能 **非负** 值 `k`。如果不存在这样的 `k`，返回 -1。

数组的 **子集** 是指从数组中选择的一些元素（可能为空）。

**示例 1：**

**输入：** nums = \[2,0,2\], queries = \[\[0,2,1\],\[0,2,1\],\[1,1,3\]\]

**输出：** 2

**解释：**

- **对于查询 0 （l = 0, r = 2, val = 1）：**

  - 将下标 `[0, 2]` 的值减 1。
  - 数组变为 `[1, 0, 1]`。
- **对于查询 1 （l = 0, r = 2, val = 1）：**

  - 将下标 `[0, 2]` 的值减 1。
  - 数组变为 `[0, 0, 0]`，这就是一个零数组。因此，最小的 `k` 值为 2。

**示例 2：**

**输入：** nums = \[4,3,2,1\], queries = \[\[1,3,2\],\[0,2,1\]\]

**输出：** -1

**解释：**

即使执行完所有查询，也无法使 `nums` 变为零数组。

**示例 3：**

**输入：** nums = \[1,2,3,2,1\], queries = \[\[0,1,1\],\[1,2,1\],\[2,3,2\],\[3,4,1\],\[4,4,1\]\]

**输出：** 4

**解释：**

- **对于查询 0 （l = 0, r = 1, val = 1）：**

  - 将下标 `[0, 1]` 的值减 1。
  - 数组变为 `[0, 1, 3, 2, 1]`。
- **对于查询 1 （l = 1, r = 2, val = 1）：**

  - 将下标 `[1, 2]` 的值减 1。
  - 数组变为 `[0, 0, 2, 2, 1]`。
- **对于查询 2 （l = 2, r = 3, val = 2）：**

  - 将下标 `[2, 3]` 的值减 2。
  - 数组变为 `[0, 0, 0, 0, 1]`。
- **对于查询 3 （l = 3, r = 4, val = 1）：**

  - 将下标 `4` 的值减 1。
  - 数组变为 `[0, 0, 0, 0, 0]`。因此，最小的 `k` 值为 4。

**示例 4：**

**输入：** nums = \[1,2,3,2,6\], queries = \[\[0,1,1\],\[0,2,1\],\[1,4,2\],\[4,4,4\],\[3,4,1\],\[4,4,5\]\]

**输出：** 4

**提示：**

- `1 <= nums.length <= 10`
- `0 <= nums[i] <= 1000`
- `1 <= queries.length <= 1000`
- `queries[i] = [li, ri, vali]`
- `0 <= li <= ri < nums.length`
- `1 <= vali <= 10`

## English Statement

You are given an integer array `nums` of length `n` and a 2D array `queries`, where `queries[i] = [li, ri, vali]`.

Each `queries[i]` represents the following action on `nums`:

- Select a subset of indices in the range `[li, ri]` from `nums`.
- Decrement the value at each selected index by **exactly** `vali`.

A **Zero Array** is an array with all its elements equal to 0.

Return the **minimum** possible **non-negative** value of `k`, such that after processing the first `k` queries in **sequence**, `nums` becomes a **Zero Array**. If no such `k` exists, return -1.

**Example 1:**

**Input:** nums = \[2,0,2\], queries = \[\[0,2,1\],\[0,2,1\],\[1,1,3\]\]

**Output:** 2

**Explanation:**

- **For query 0 (l = 0, r = 2, val = 1):**

  - Decrement the values at indices `[0, 2]` by 1.
  - The array will become `[1, 0, 1]`.
- **For query 1 (l = 0, r = 2, val = 1):**

  - Decrement the values at indices `[0, 2]` by 1.
  - The array will become `[0, 0, 0]`, which is a Zero Array. Therefore, the minimum value of `k` is 2.

**Example 2:**

**Input:** nums = \[4,3,2,1\], queries = \[\[1,3,2\],\[0,2,1\]\]

**Output:** -1

**Explanation:**

It is impossible to make nums a Zero Array even after all the queries.

**Example 3:**

**Input:** nums = \[1,2,3,2,1\], queries = \[\[0,1,1\],\[1,2,1\],\[2,3,2\],\[3,4,1\],\[4,4,1\]\]

**Output:** 4

**Explanation:**

- **For query 0 (l = 0, r = 1, val = 1):**

  - Decrement the values at indices `[0, 1]` by `1`.
  - The array will become `[0, 1, 3, 2, 1]`.
- **For query 1 (l = 1, r = 2, val = 1):**

  - Decrement the values at indices `[1, 2]` by 1.
  - The array will become `[0, 0, 2, 2, 1]`.
- **For query 2 (l = 2, r = 3, val = 2):**

  - Decrement the values at indices `[2, 3]` by 2.
  - The array will become `[0, 0, 0, 0, 1]`.
- **For query 3 (l = 3, r = 4, val = 1):**

  - Decrement the value at index 4 by 1.
  - The array will become `[0, 0, 0, 0, 0]`. Therefore, the minimum value of `k` is 4.

**Example 4:**

**Input:** nums = \[1,2,3,2,6\], queries = \[\[0,1,1\],\[0,2,1\],\[1,4,2\],\[4,4,4\],\[3,4,1\],\[4,4,5\]\]

**Output:** 4

**Constraints:**

- `1 <= nums.length <= 10`
- `0 <= nums[i] <= 1000`
- `1 <= queries.length <= 1000`
- `queries[i] = [li, ri, vali]`
- `0 <= li <= ri < nums.length`
- `1 <= vali <= 10`

## Hints

- Use dynamic programming.
- For each `nums[i]`, use DP to check whether the `queries[.][2]` values (i.e., the `val` values) of the queries that affect it can form a combination with a sum equal to `nums[i]`.

## Similar Questions

- [零数组变换 I](https://leetcode.cn/problems/zero-array-transformation-i/) (Medium)
- [零数组变换 II](https://leetcode.cn/problems/zero-array-transformation-ii/) (Medium)
- [零数组变换 III](https://leetcode.cn/problems/zero-array-transformation-iii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minZeroArray(self, nums: List[int], queries: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minZeroArray(vector<int>& nums, vector<vector<int>>& queries) {
        
    }
};
```
