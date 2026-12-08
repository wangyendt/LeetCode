---
id: "4017"
slug: "peaks-in-array-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["segment-tree","array","divide-and-conquer"]
ac_rate: 64.29418742586003
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/peaks-in-array-ii/"
leetcode_com_url: "https://leetcode.com/problems/peaks-in-array-ii/"
---

# 4017. 数组中的峰值 II / Peaks in Array II

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个二维整数数组 `queries`。

如果满足以下条件，**子数组** `nums[i..j]` 被称为 **峰值子数组**：

- 其长度 **至少** 为 3。
- 存在一个下标 `k` 使得 `i < k < j` 且：

  - `nums[k] > nums[k - 1]`
  - `nums[k] > nums[k + 1]`

你需要处理以下两种类型的查询：

- `[1, li, ri]`：计算完全包含在 `nums[li..ri]` 中的 **峰值子数组** 的数量。
- `[2, indexi, vali]`：将 `nums[indexi]` 更新为 `vali`。此更新适用于所有后续查询。

返回一个数组 `answer`，其中 `answer[i]` 是按出现顺序排列的第 `i` 个类型 1 查询的答案。

**子数组** 是数组中连续的 **非空** 元素序列。

**示例 1：**

**输入：** nums = \[1,3,2,4\], queries = \[\[1,0,3\],\[2,1,1\],\[1,0,3\]\]

**输出：** \[2,0\]

**解释：**

- 查询 `[1, 0, 3]`：

  - `[1, 3, 2]`：选择 `k = 1`。则 `nums[k] = 3`，`nums[k - 1] = 1`，且 `nums[k + 1] = 2`。因为 `3 > 1` 且 `3 > 2`，这是一个峰值子数组。
  - `[1, 3, 2, 4]`：选择 `k = 1`。则 `nums[k] = 3`，`nums[k - 1] = 1`，且 `nums[k + 1] = 2`。因为 `3 > 1` 且 `3 > 2`，这是一个峰值子数组。
- 查询 `[2, 1, 1]`：将 `nums[1]` 更新为 1。数组变为 `[1, 1, 2, 4]`。
- 查询 `[1, 0, 3]`：现在没有峰值子数组。
- 因此，`answer = [2, 0]`。

**示例 2：**

**输入：** nums = \[9,8,9,8\], queries = \[\[1,1,3\],\[2,2,1\],\[1,0,2\]\]

**输出：** \[1,0\]

**解释：**

- 查询 `[1, 1, 3]`：

  - `nums[1..3] = [8, 9, 8]`：选择 `k = 2`。则 `nums[k] = 9`，`nums[k - 1] = 8`，且 `nums[k + 1] = 8`。因为 `9 > 8` 且 `9 > 8`，这是一个峰值子数组。
- 查询 `[2, 2, 1]`：将 `nums[2]` 更新为 1。数组变为 `[9, 8, 1, 8]`。
- 查询 `[1, 0, 2]`：没有峰值子数组。
- 因此，`answer = [1, 0]`。

**示例 3：**

**输入：** nums = \[3,6,2,7,1\], queries = \[\[1,1,3\],\[2,3,0\],\[1,0,4\]\]

**输出：** \[0,3\]

**解释：**

- 查询 `[1, 1, 3]`：唯一长度至少为 3 的子数组是 `[6, 2, 7]`。其唯一可能的峰值下标是 `k = 2`，但 `nums[2] = 2` 小于 `nums[1] = 6` 和 `nums[3] = 7`，因此它不是一个峰值子数组。
- 查询 `[2, 3, 0]`：将 `nums[3]` 更新为 0。数组变为 `[3, 6, 2, 0, 1]`。
- 查询 `[1, 0, 4]`：

  - `[3, 6, 2]`：选择 `k = 1`。则 `nums[k] = 6`，`nums[k - 1] = 3`，且 `nums[k + 1] = 2`。因为 `6 > 3` 且 `6 > 2`，这是一个峰值子数组。
  - `[3, 6, 2, 0]`：选择 `k = 1`。则 `nums[k] = 6`，`nums[k - 1] = 3`，且 `nums[k + 1] = 2`。因为 `6 > 3` 且 `6 > 2`，这是一个峰值子数组。
  - `[3, 6, 2, 0, 1]`：选择 `k = 1`。则 `nums[k] = 6`，`nums[k - 1] = 3`，且 `nums[k + 1] = 2`。因为 `6 > 3` 且 `6 > 2`，这是一个峰值子数组。
- 因此，`answer = [0, 3]`。

**提示：**

- `3 <= n == nums.length <= 105`
- `0 <= nums[i] <= 105`
- `1 <= queries.length <= 105`
- `queries[i] = [1, li, ri]` 或 `queries[i] = [2, indexi, vali]`
- `0 <= li < ri <= n - 1`
- `0 <= indexi <= n - 1`
- `0 <= vali <= 105`

## English Statement

You are given an integer array `nums` of length `n` and a 2D integer array `queries`.

A **subarray** `nums[i..j]` is called a **peak subarray** if:

- Its length is **at least** 3.
- There exists an index `k` such that `i < k < j` and:

  - `nums[k] > nums[k - 1]`
  - `nums[k] > nums[k + 1]`

You have to process queries of two types:

- `[1, li, ri]`: Calculate the number of **peak subarrays** fully contained within `nums[li..ri]`.
- `[2, indexi, vali]`: Update `nums[indexi]` to `vali`. This update applies to all subsequent queries.

Return an array `answer`, where `answer[i]` is the answer to the `ith` query of type 1 in the order they appear.

**Example 1:**

**Input:** nums = \[1,3,2,4\], queries = \[\[1,0,3\],\[2,1,1\],\[1,0,3\]\]

**Output:** \[2,0\]

**Explanation:**​​​​​​​

- Query `[1, 0, 3]`:

  - `[1, 3, 2]`: choose `k = 1`. Then `nums[k] = 3`, `nums[k - 1] = 1`, and `nums[k + 1] = 2`. Since `3 > 1` and `3 > 2`, this is a peak subarray.
  - `[1, 3, 2, 4]`: choose `k = 1`. Then `nums[k] = 3`, `nums[k - 1] = 1`, and `nums[k + 1] = 2`. Since `3 > 1` and `3 > 2`, this is a peak subarray.
- Query `[2, 1, 1]`: Update `nums[1]` to 1. The array becomes `[1, 1, 2, 4]`.
- Query `[1, 0, 3]`: There are no peak subarrays now.
- Thus, `answer = [2, 0]`.

**Example 2:**

**Input:** nums = \[9,8,9,8\], queries = \[\[1,1,3\],\[2,2,1\],\[1,0,2\]\]

**Output:** \[1,0\]

**Explanation:**

- Query `[1, 1, 3]`:

  - `nums[1..3] = [8, 9, 8]`: choose `k = 2`. Then `nums[k] = 9`, `nums[k - 1] = 8`, and `nums[k + 1] = 8`. Since `9 > 8` and `9 > 8`, this is a peak subarray.
- Query `[2, 2, 1]`: Update `nums[2]` to 1. The array becomes `[9, 8, 1, 8]`.
- Query `[1, 0, 2]`: There are no peak subarrays.
- Thus, `answer = [1, 0]`.

**Example 3:**

**Input:** nums = \[3,6,2,7,1\], queries = \[\[1,1,3\],\[2,3,0\],\[1,0,4\]\]

**Output:** \[0,3\]

**Explanation:**

- Query `[1, 1, 3]`: The only subarray of length at least 3 is `[6, 2, 7]`. Its only possible peak index is `k = 2`, but `nums[2] = 2` is less than both `nums[1] = 6` and `nums[3] = 7`, so it is not a peak subarray.
- Query `[2, 3, 0]`: Update `nums[3]` to 0. The array becomes `[3, 6, 2, 0, 1]`.
- Query `[1, 0, 4]`:

  - `[3, 6, 2]`: choose `k = 1`. Then `nums[k] = 6`, `nums[k - 1] = 3`, and `nums[k + 1] = 2`. Since `6 > 3` and `6 > 2`, this is a peak subarray.
  - `[3, 6, 2, 0]`: choose `k = 1`. Then `nums[k] = 6`, `nums[k - 1] = 3`, and `nums[k + 1] = 2`. Since `6 > 3` and `6 > 2`, this is a peak subarray.
  - `[3, 6, 2, 0, 1]`: choose `k = 1`. Then `nums[k] = 6`, `nums[k - 1] = 3`, and `nums[k + 1] = 2`. Since `6 > 3` and `6 > 2`, this is a peak subarray.
- Thus, `answer = [0, 3]`.

**Constraints:**

- `3 <= n == nums.length <= 105`
- `0 <= nums[i] <= 105`
- `1 <= queries.length <= 105`
- `queries[i] = [1, li, ri]` or `queries[i] = [2, indexi, vali]`
- `0 <= li < ri <= n - 1`
- `0 <= indexi <= n - 1`
- `0 <= vali <= 105`

## Hints

- Maintain all indices `p` such that `nums[p] > nums[p - 1]` and `nums[p] > nums[p + 1]`. After updating `nums[index]`, only the peak status of `index - 1`, `index`, and `index + 1` can change.
- Suppose the peak indices strictly inside a query range `[l, r]` are `p1 < ... < pt`. Attribute every peak subarray to its leftmost peak. Its total contribution is `(p1 - l)(r - p1) + sum((pi - pi-1)(r - pi))` for `2 <= i <= t`.
- Store the peak indices in a sorted set. For every peak `p`, let `prev(p)` be the preceding peak and maintain `value[p] = p * (p - prev(p))` in a Fenwick tree. If no preceding peak exists, use 0 as `prev(p)`.
- For a query, let `a` and `b` be the first and last peaks strictly inside `[l, r]`, and let `q = prev(a)`. If no such peak exists, the answer is 0. Otherwise, if `W` is the Fenwick-tree sum of `value[p]` from `a` through `b`, the answer is `r * (b - l) - W + a * (l - q)`.

## Similar Questions

- [数组中的峰值](https://leetcode.cn/problems/peaks-in-array/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countOfPeaks(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> countOfPeaks(vector<int>& nums, vector<vector<int>>& queries) {
        
    }
};
```
