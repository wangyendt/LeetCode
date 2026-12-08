---
id: "3355"
slug: "zero-array-transformation-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","prefix-sum"]
ac_rate: 57.58356562273079
likes: 68
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/zero-array-transformation-i/"
leetcode_com_url: "https://leetcode.com/problems/zero-array-transformation-i/"
---

# 3355. 零数组变换 I / Zero Array Transformation I

## 中文题目

给定一个长度为 `n` 的整数数组 `nums` 和一个二维数组 `queries`，其中 `queries[i] = [li, ri]`。

对于每个查询 `queries[i]`：

- 在 `nums` 的下标范围 `[li, ri]` 内选择一个下标 子集。
- 将选中的每个下标对应的元素值减 1。

**零数组** 是指所有元素都等于 0 的数组。

如果在按顺序处理所有查询后，可以将 `nums` 转换为 **零数组** ，则返回 `true`，否则返回 `false`。

**示例 1：**

**输入：** nums = \[1,0,1\], queries = \[\[0,2\]\]

**输出：** true

**解释：**

- **对于 i = 0：**

  - 选择下标子集 `[0, 2]` 并将这些下标处的值减 1。
  - 数组将变为 `[0, 0, 0]`，这是一个零数组。

**示例 2：**

**输入：** nums = \[4,3,2,1\], queries = \[\[1,3\],\[0,2\]\]

**输出：** false

**解释：**

- **对于 i = 0：**

  - 选择下标子集 `[1, 2, 3]` 并将这些下标处的值减 1。
  - 数组将变为 `[4, 2, 1, 0]`。
- **对于 i = 1：**

  - 选择下标子集 `[0, 1, 2]` 并将这些下标处的值减 1。
  - 数组将变为 `[3, 1, 0, 0]`，这不是一个零数组。

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 105`
- `1 <= queries.length <= 105`
- `queries[i].length == 2`
- `0 <= li <= ri < nums.length`

## English Statement

You are given an integer array `nums` of length `n` and a 2D array `queries`, where `queries[i] = [li, ri]`.

For each `queries[i]`:

- Select a subset of indices within the range `[li, ri]` in `nums`.
- Decrement the values at the selected indices by 1.

A **Zero Array** is an array where all elements are equal to 0.

Return `true` if it is *possible* to transform `nums` into a **Zero Array** after processing all the queries sequentially, otherwise return `false`.

**Example 1:**

**Input:** nums = \[1,0,1\], queries = \[\[0,2\]\]

**Output:** true

**Explanation:**

- **For i = 0:**

  - Select the subset of indices as `[0, 2]` and decrement the values at these indices by 1.
  - The array will become `[0, 0, 0]`, which is a Zero Array.

**Example 2:**

**Input:** nums = \[4,3,2,1\], queries = \[\[1,3\],\[0,2\]\]

**Output:** false

**Explanation:**

- **For i = 0:**

  - Select the subset of indices as `[1, 2, 3]` and decrement the values at these indices by 1.
  - The array will become `[4, 2, 1, 0]`.
- **For i = 1:**

  - Select the subset of indices as `[0, 1, 2]` and decrement the values at these indices by 1.
  - The array will become `[3, 1, 0, 0]`, which is not a Zero Array.

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 105`
- `1 <= queries.length <= 105`
- `queries[i].length == 2`
- `0 <= li <= ri < nums.length`

## Hints

- Can we use difference array and prefix sum to check if an index can be made zero?

## Similar Questions

- [零数组变换 IV](https://leetcode.cn/problems/zero-array-transformation-iv/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def isZeroArray(self, nums: List[int], queries: List[List[int]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isZeroArray(vector<int>& nums, vector<vector<int>>& queries) {
        
    }
};
```
