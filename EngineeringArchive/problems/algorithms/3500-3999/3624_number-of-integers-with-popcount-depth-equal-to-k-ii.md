---
id: "3624"
slug: "number-of-integers-with-popcount-depth-equal-to-k-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["binary-indexed-tree","segment-tree","array","divide-and-conquer"]
ac_rate: 50.95132743362832
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-integers-with-popcount-depth-equal-to-k-ii/"
leetcode_com_url: "https://leetcode.com/problems/number-of-integers-with-popcount-depth-equal-to-k-ii/"
---

# 3624. 位计数深度为 K 的整数数目 II / Number of Integers With Popcount-Depth Equal to K II

## 中文题目

给你一个整数数组 `nums`。

对于任意正整数 `x`，定义以下序列：

- `p0 = x`
- `pi+1 = popcount(pi)`，对于所有 `i >= 0`，其中 `popcount(y)` 表示整数 `y` 的二进制表示中 1 的个数。

这个序列最终会收敛到值 1。

**popcount-depth**（位计数深度）定义为满足 `pd = 1` 的最小整数 `d >= 0`。

例如，当 `x = 7`（二进制表示为 `"111"`）时，该序列为：`7 → 3 → 2 → 1`，因此 7 的 popcount-depth 为 3。

此外，给定一个二维整数数组 `queries`，其中每个 `queries[i]` 可以是以下两种类型之一：

- `[1, l, r, k]` - **计算**在区间 `[l, r]` 中，满足 `nums[j]` 的 **popcount-depth** 等于 `k` 的索引 `j` 的数量。
- `[2, idx, val]` - **将** `nums[idx]` 更新为 `val`。

返回一个整数数组 `answer`，其中 `answer[i]` 表示第 `i` 个类型为 `[1, l, r, k]` 的查询的结果。

**示例 1：**

**输入：** nums = \[2,4\], queries = \[\[1,0,1,1\],\[2,1,1\],\[1,0,1,0\]\]

**输出：** \[2,1\]

**解释：**

| `i` | `queries[i]` | `nums` | binary(`nums`) | popcount-<br> depth | `[l, r]` | `k` | 有效<br> `nums[j]` | 更新后的<br> `nums` | 答案 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | \[1,0,1,1\] | \[2,4\] | \[10, 100\] | \[1, 1\] | \[0, 1\] | 1 | \[0, 1\] | — | 2 |
| 1 | \[2,1,1\] | \[2,4\] | \[10, 100\] | \[1, 1\] | — | — | — | \[2,1\] | — |
| 2 | \[1,0,1,0\] | \[2,1\] | \[10, 1\] | \[1, 0\] | \[0, 1\] | 0 | \[1\] | — | 1 |

因此，最终 `answer` 为 `[2, 1]`。

**示例 2：**

**输入：**nums = \[3,5,6\], queries = \[\[1,0,2,2\],\[2,1,4\],\[1,1,2,1\],\[1,0,1,0\]\]

**输出：**\[3,1,0\]

**解释：**

| `i` | `queries[i]` | `nums` | binary(`nums`) | popcount-<br> depth | `[l, r]` | `k` | 有效<br> `nums[j]` | 更新后的<br> `nums` | 答案 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | \[1,0,2,2\] | \[3, 5, 6\] | \[11, 101, 110\] | \[2, 2, 2\] | \[0, 2\] | 2 | \[0, 1, 2\] | — | 3 |
| 1 | \[2,1,4\] | \[3, 5, 6\] | \[11, 101, 110\] | \[2, 2, 2\] | — | — | — | \[3, 4, 6\] | — |
| 2 | \[1,1,2,1\] | \[3, 4, 6\] | \[11, 100, 110\] | \[2, 1, 2\] | \[1, 2\] | 1 | \[1\] | — | 1 |
| 3 | \[1,0,1,0\] | \[3, 4, 6\] | \[11, 100, 110\] | \[2, 1, 2\] | \[0, 1\] | 0 | \[\] | — | 0 |

因此，最终 `answer` 为 `[3, 1, 0]` 。

**示例 3：**

**输入：**nums = \[1,2\], queries = \[\[1,0,1,1\],\[2,0,3\],\[1,0,0,1\],\[1,0,0,2\]\]

**输出：**\[1,0,1\]

**解释：**

| `i` | `queries[i]` | `nums` | binary(`nums`) | popcount-<br> depth | `[l, r]` | `k` | 有效<br> `nums[j]` | 更新后的<br> `nums` | 答案 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | \[1,0,1,1\] | \[1, 2\] | \[1, 10\] | \[0, 1\] | \[0, 1\] | 1 | \[1\] | — | 1 |
| 1 | \[2,0,3\] | \[1, 2\] | \[1, 10\] | \[0, 1\] | — | — | — | \[3, 2\] |  |
| 2 | \[1,0,0,1\] | \[3, 2\] | \[11, 10\] | \[2, 1\] | \[0, 0\] | 1 | \[\] | — | 0 |
| 3 | \[1,0,0,2\] | \[3, 2\] | \[11, 10\] | \[2, 1\] | \[0, 0\] | 2 | \[0\] | — | 1 |

因此，最终 `answer` 为 `[1, 0, 1]` 。

**提示：**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 1015`
- `1 <= queries.length <= 105`
- `queries[i].length == 3` 或 `4`

  - `queries[i] == [1, l, r, k]` 或
  - `queries[i] == [2, idx, val]`
  - `0 <= l <= r <= n - 1`
  - `0 <= k <= 5`
  - `0 <= idx <= n - 1`
  - `1 <= val <= 1015`

## English Statement

You are given an integer array `nums`.

For any positive integer `x`, define the following sequence:

- `p0 = x`
- `pi+1 = popcount(pi)` for all `i >= 0`, where `popcount(y)` is the number of set bits (1's) in the binary representation of `y`.

This sequence will eventually reach the value 1.

The **popcount-depth** of `x` is defined as the **smallest** integer `d >= 0` such that `pd = 1`.

For example, if `x = 7` (binary representation `"111"`). Then, the sequence is: `7 → 3 → 2 → 1`, so the popcount-depth of 7 is 3.

You are also given a 2D integer array `queries`, where each `queries[i]` is either:

- `[1, l, r, k]` - **Determine** the number of indices `j` such that `l <= j <= r` and the **popcount-depth** of `nums[j]` is equal to `k`.
- `[2, idx, val]` - **Update** `nums[idx]` to `val`.

Return an integer array `answer`, where `answer[i]` is the number of indices for the `ith` query of type `[1, l, r, k]`.

**Example 1:**

**Input:** nums = \[2,4\], queries = \[\[1,0,1,1\],\[2,1,1\],\[1,0,1,0\]\]

**Output:** \[2,1\]

**Explanation:**

| `i` | `queries[i]` | `nums` | binary(`nums`) | popcount-<br> depth | `[l, r]` | `k` | Valid<br> `nums[j]` | updated<br> `nums` | Answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | \[1,0,1,1\] | \[2,4\] | \[10, 100\] | \[1, 1\] | \[0, 1\] | 1 | \[0, 1\] | — | 2 |
| 1 | \[2,1,1\] | \[2,4\] | \[10, 100\] | \[1, 1\] | — | — | — | \[2,1\] | — |
| 2 | \[1,0,1,0\] | \[2,1\] | \[10, 1\] | \[1, 0\] | \[0, 1\] | 0 | \[1\] | — | 1 |

Thus, the final `answer` is `[2, 1]`.

**Example 2:**

**Input:** nums = \[3,5,6\], queries = \[\[1,0,2,2\],\[2,1,4\],\[1,1,2,1\],\[1,0,1,0\]\]

**Output:** \[3,1,0\]

**Explanation:**

| `i` | `queries[i]` | `nums` | binary(`nums`) | popcount-<br> depth | `[l, r]` | `k` | Valid<br> `nums[j]` | updated<br> `nums` | Answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | \[1,0,2,2\] | \[3, 5, 6\] | \[11, 101, 110\] | \[2, 2, 2\] | \[0, 2\] | 2 | \[0, 1, 2\] | — | 3 |
| 1 | \[2,1,4\] | \[3, 5, 6\] | \[11, 101, 110\] | \[2, 2, 2\] | — | — | — | \[3, 4, 6\] | — |
| 2 | \[1,1,2,1\] | \[3, 4, 6\] | \[11, 100, 110\] | \[2, 1, 2\] | \[1, 2\] | 1 | \[1\] | — | 1 |
| 3 | \[1,0,1,0\] | \[3, 4, 6\] | \[11, 100, 110\] | \[2, 1, 2\] | \[0, 1\] | 0 | \[\] | — | 0 |

Thus, the final `answer` is `[3, 1, 0]`.

**Example 3:**

**Input:** nums = \[1,2\], queries = \[\[1,0,1,1\],\[2,0,3\],\[1,0,0,1\],\[1,0,0,2\]\]

**Output:** \[1,0,1\]

**Explanation:**

| `i` | `queries[i]` | `nums` | binary(`nums`) | popcount-<br> depth | `[l, r]` | `k` | Valid<br> `nums[j]` | updated<br> `nums` | Answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | \[1,0,1,1\] | \[1, 2\] | \[1, 10\] | \[0, 1\] | \[0, 1\] | 1 | \[1\] | — | 1 |
| 1 | \[2,0,3\] | \[1, 2\] | \[1, 10\] | \[0, 1\] | — | — | — | \[3, 2\] |  |
| 2 | \[1,0,0,1\] | \[3, 2\] | \[11, 10\] | \[2, 1\] | \[0, 0\] | 1 | \[\] | — | 0 |
| 3 | \[1,0,0,2\] | \[3, 2\] | \[11, 10\] | \[2, 1\] | \[0, 0\] | 2 | \[0\] | — | 1 |

Thus, the final `answer` is `[1, 0, 1]`.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 1015`
- `1 <= queries.length <= 105`
- `queries[i].length == 3` or `4`

  - `queries[i] == [1, l, r, k]` or,
  - `queries[i] == [2, idx, val]`
  - `0 <= l <= r <= n - 1`
  - `0 <= k <= 5`
  - `0 <= idx <= n - 1`
  - `1 <= val <= 1015`

## Hints

- Precompute `depth[i]` for each `nums[i]` by applying popcount until you reach 1.
- Maintain six Fenwick trees `fenw[0]` through `fenw[5]`, where `fenw[d]` stores a 1 at index `i` iff `depth[i] == d`.
- For an update `[2, idx, val]`, remove index idx from its old `fenw[old_depth]` and insert into `fenw[new_depth]`; for a query `[1, l, r, k]`, return `fenw[k].query(r) - fenw[k].query(l-1)`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def popcountDepth(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> popcountDepth(vector<long long>& nums, vector<vector<long long>>& queries) {
        
    }
};
```
