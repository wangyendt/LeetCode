---
id: "3356"
slug: "zero-array-transformation-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","binary-search","prefix-sum"]
ac_rate: 45.214860898577626
likes: 60
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/zero-array-transformation-ii/"
leetcode_com_url: "https://leetcode.com/problems/zero-array-transformation-ii/"
---

# 3356. 零数组变换 II / Zero Array Transformation II

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个二维数组 `queries`，其中 `queries[i] = [li, ri, vali]`。

每个 `queries[i]` 表示在 `nums` 上执行以下操作：

- 将 `nums` 中 `[li, ri]` 范围内的每个下标对应元素的值 **最多** 减少 `vali`。
- 每个下标的减少的数值可以**独立**选择。

**零数组** 是指所有元素都等于 0 的数组。

返回 `k` 可以取到的 **最小****非负** 值，使得在 **顺序** 处理前 `k` 个查询后，`nums` 变成 **零数组**。如果不存在这样的 `k`，则返回 -1。

**示例 1：**

**输入：** nums = \[2,0,2\], queries = \[\[0,2,1\],\[0,2,1\],\[1,1,3\]\]

**输出：** 2

**解释：**

- **对于 i = 0（l = 0, r = 2, val = 1）：**

  - 在下标 `[0, 1, 2]` 处分别减少 `[1, 0, 1]`。
  - 数组将变为 `[1, 0, 1]`。
- **对于 i = 1（l = 0, r = 2, val = 1）：**

  - 在下标 `[0, 1, 2]` 处分别减少 `[1, 0, 1]`。
  - 数组将变为 `[0, 0, 0]`，这是一个零数组。因此，`k` 的最小值为 2。

**示例 2：**

**输入：** nums = \[4,3,2,1\], queries = \[\[1,3,2\],\[0,2,1\]\]

**输出：** -1

**解释：**

- **对于 i = 0（l = 1, r = 3, val = 2）：**

  - 在下标 `[1, 2, 3]` 处分别减少 `[2, 2, 1]`。
  - 数组将变为 `[4, 1, 0, 0]`。
- **对于 i = 1（l = 0, r = 2, val = 1）：**

  - 在下标 `[0, 1, 2]` 处分别减少 `[1, 1, 0]`。
  - 数组将变为 `[3, 0, 0, 0]`，这不是一个零数组。

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 5 * 105`
- `1 <= queries.length <= 105`
- `queries[i].length == 3`
- `0 <= li <= ri < nums.length`
- `1 <= vali <= 5`

## English Statement

You are given an integer array `nums` of length `n` and a 2D array `queries` where `queries[i] = [li, ri, vali]`.

Each `queries[i]` represents the following action on `nums`:

- Decrement the value at each index in the range `[li, ri]` in `nums` by **at most** `vali`.
- The amount by which each value is decremented can be chosen **independently** for each index.

A **Zero Array** is an array with all its elements equal to 0.

Return the **minimum** possible **non-negative** value of `k`, such that after processing the first `k` queries in **sequence**, `nums` becomes a **Zero Array**. If no such `k` exists, return -1.

**Example 1:**

**Input:** nums = \[2,0,2\], queries = \[\[0,2,1\],\[0,2,1\],\[1,1,3\]\]

**Output:** 2

**Explanation:**

- **For i = 0 (l = 0, r = 2, val = 1):**

  - Decrement values at indices `[0, 1, 2]` by `[1, 0, 1]` respectively.
  - The array will become `[1, 0, 1]`.
- **For i = 1 (l = 0, r = 2, val = 1):**

  - Decrement values at indices `[0, 1, 2]` by `[1, 0, 1]` respectively.
  - The array will become `[0, 0, 0]`, which is a Zero Array. Therefore, the minimum value of `k` is 2.

**Example 2:**

**Input:** nums = \[4,3,2,1\], queries = \[\[1,3,2\],\[0,2,1\]\]

**Output:** -1

**Explanation:**

- **For i = 0 (l = 1, r = 3, val = 2):**

  - Decrement values at indices `[1, 2, 3]` by `[2, 2, 1]` respectively.
  - The array will become `[4, 1, 0, 0]`.
- **For i = 1 (l = 0, r = 2, val = 1):**

  - Decrement values at indices `[0, 1, 2]` by `[1, 1, 0]` respectively.
  - The array will become `[3, 0, 0, 0]`, which is not a Zero Array.

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 5 * 105`
- `1 <= queries.length <= 105`
- `queries[i].length == 3`
- `0 <= li <= ri < nums.length`
- `1 <= vali <= 5`

## Hints

- Can we apply binary search here?
- Utilize a difference array to optimize the processing of queries.

## Similar Questions

- [航班预订统计](https://leetcode.cn/problems/corporate-flight-bookings/) (Medium)
- [使数组互补的最少操作次数](https://leetcode.cn/problems/minimum-moves-to-make-array-complementary/) (Medium)
- [零数组变换 IV](https://leetcode.cn/problems/zero-array-transformation-iv/) (Medium)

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
