---
id: "3572"
slug: "maximize-ysum-by-picking-a-triplet-of-distinct-xvalues"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","sorting","heap-priority-queue"]
ac_rate: 65.05464480874316
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-ysum-by-picking-a-triplet-of-distinct-xvalues/"
leetcode_com_url: "https://leetcode.com/problems/maximize-ysum-by-picking-a-triplet-of-distinct-xvalues/"
---

# 3572. 选择不同 X 值三元组使 Y 值之和最大 / Maximize Y‑Sum by Picking a Triplet of Distinct X‑Values

## 中文题目

给你两个整数数组 `x` 和 `y`，长度均为 `n`。你必须选择三个 **不同** 的下标 `i` ，`j` 和 `k`，满足以下条件：

- `x[i] != x[j]`
- `x[j] != x[k]`
- `x[k] != x[i]`

你的目标是在满足这些条件下 **最大化** `y[i] + y[j] + y[k]` 的值。返回通过选择这样一组三元组下标所能获得的 **最大** 可能和。

如果不存在这样的三元组，返回 -1。

**示例 1：**

**输入：**x = \[1,2,1,3,2\], y = \[5,3,4,6,2\]

**输出：**14

**解释：**

- 选择 `i = 0`（`x[i] = 1`，`y[i] = 5`），`j = 1`（`x[j] = 2`，`y[j] = 3`），`k = 3`（`x[k] = 3`，`y[k] = 6`）。
- 选出的三个 `x` 中的值互不相同。`5 + 3 + 6 = 14` 是我们能获得的最大值。因此输出为 14。

**示例 2：**

**输入：**x = \[1,2,1,2\], y = \[4,5,6,7\]

**输出：**-1

**解释：**

- `x` 中只有两个不同的值。因此输出为 -1。

**提示：**

- `n == x.length == y.length`
- `3 <= n <= 105`
- `1 <= x[i], y[i] <= 106`

## English Statement

You are given two integer arrays `x` and `y`, each of length `n`. You must choose three **distinct** indices `i`, `j`, and `k` such that:

- `x[i] != x[j]`
- `x[j] != x[k]`
- `x[k] != x[i]`

Your goal is to **maximize** the value of `y[i] + y[j] + y[k]` under these conditions. Return the **maximum** possible sum that can be obtained by choosing such a triplet of indices.

If no such triplet exists, return -1.

**Example 1:**

**Input:** x = \[1,2,1,3,2\], y = \[5,3,4,6,2\]

**Output:** 14

**Explanation:**

- Choose `i = 0` (`x[i] = 1`, `y[i] = 5`), `j = 1` (`x[j] = 2`, `y[j] = 3`), `k = 3` (`x[k] = 3`, `y[k] = 6`).
- All three values chosen from `x` are distinct. `5 + 3 + 6 = 14` is the maximum we can obtain. Hence, the output is 14.

**Example 2:**

**Input:** x = \[1,2,1,2\], y = \[4,5,6,7\]

**Output:** -1

**Explanation:**

- There are only two distinct values in `x`. Hence, the output is -1.

**Constraints:**

- `n == x.length == y.length`
- `3 <= n <= 105`
- `1 <= x[i], y[i] <= 106`

## Hints

- For each unique `x`, keep only the maximum `y`; all other pairs with the same `x` are redundant.
- Sort the pairs by `x` so that identical `x` values form contiguous blocks, then take the maximum `y` from each block.
- Alternatively, use a map (or dictionary) from `x` to its largest `y`.

## Similar Questions

- [三个无重叠子数组的最大和](https://leetcode.cn/problems/maximum-sum-of-3-non-overlapping-subarrays/) (Hard)
- [受标签影响的最大值](https://leetcode.cn/problems/largest-values-from-labels/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxSumDistinctTriplet(self, x: List[int], y: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxSumDistinctTriplet(vector<int>& x, vector<int>& y) {
        
    }
};
```
