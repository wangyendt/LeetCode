---
id: "3762"
slug: "minimum-operations-to-equalize-subarrays"
difficulty: "Hard"
category: "Algorithms"
tags: ["binary-indexed-tree","segment-tree","array","math","binary-search","sorting"]
ac_rate: 47.26648351648352
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-equalize-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-equalize-subarrays/"
---

# 3762. 使数组元素相等的最小操作次数 / Minimum Operations to Equalize Subarrays

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。

在一次操作中，你可以恰好将 `nums` 中的某个元素 **增加或减少** `k` 。

还给定一个二维整数数组 `queries`，其中每个 `queries[i] = [li, ri]`。

对于每个查询，找到将 **子数组** `nums[li..ri]` 中的 **所有** 元素变为相等所需的 **最小** 操作次数。如果无法实现，返回 `-1`。

返回一个数组 `ans`，其中 `ans[i]` 是第 `i` 个查询的答案。

**子数组** 是数组中一个连续、**非空** 的元素序列。

**示例 1：**

**输入：** nums = \[1,4,7\], k = 3, queries = \[\[0,1\],\[0,2\]\]

**输出：** \[1,2\]

**解释：**

一种最优操作方式：

| `i` | `[li, ri]` | `nums[li..ri]` | 可行性 | 操作 | 最终<br> `nums[li..ri]` | `ans[i]` |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | \[0, 1\] | \[1, 4\] | 是 | `nums[0] + k = 1 + 3 = 4 = nums[1]` | \[4, 4\] | 1 |
| 1 | \[0, 2\] | \[1, 4, 7\] | 是 | `nums[0] + k = 1 + 3 = 4 = nums[1]`<br> `nums[2] - k = 7 - 3 = 4 = nums[1]` | \[4, 4, 4\] | 2 |

因此，`ans = [1, 2]`。

**示例 2：**

**输入：** nums = \[1,2,4\], k = 2, queries = \[\[0,2\],\[0,0\],\[1,2\]\]

**输出：** \[-1,0,1\]

**解释：**

一种最优操作方式：

| `i` | `[li, ri]` | `nums[li..ri]` | 可行性 | 操作 | 最终<br> `nums[li..ri]` | `ans[i]` |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | \[0, 2\] | \[1, 2, 4\] | 否 | - | \[1, 2, 4\] | -1 |
| 1 | \[0, 0\] | \[1\] | 是 | 已相等 | \[1\] | 0 |
| 2 | \[1, 2\] | \[2, 4\] | 是 | `nums[1] + k = 2 + 2 = 4 = nums[2]` | \[4, 4\] | 1 |

因此，`ans = [-1, 0, 1]`。

**提示：**

- `1 <= n == nums.length <= 4 × 104`
- `1 <= nums[i] <= 109`
- `1 <= k <= 109`
- `1 <= queries.length <= 4 × 104`
- `queries[i] = [li, ri]`
- `0 <= li <= ri <= n - 1`

## English Statement

You are given an integer array `nums` and an integer `k`.

In one operation, you can **increase or decrease** any element of `nums` by **exactly** `k`.

You are also given a 2D integer array `queries`, where each `queries[i] = [li, ri]`.

For each query, find the **minimum** number of operations required to make **all** elements in the **subarray** `nums[li..ri]` **equal**. If it is impossible, the answer for that query is `-1`.

Return an array `ans`, where `ans[i]` is the answer for the `ith` query.

**Example 1:**

**Input:** nums = \[1,4,7\], k = 3, queries = \[\[0,1\],\[0,2\]\]

**Output:** \[1,2\]

**Explanation:**

One optimal set of operations:

| `i` | `[li, ri]` | `nums[li..ri]` | Possibility | Operations | Final<br> `nums[li..ri]` | `ans[i]` |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | \[0, 1\] | \[1, 4\] | Yes | `nums[0] + k = 1 + 3 = 4 = nums[1]` | \[4, 4\] | 1 |
| 1 | \[0, 2\] | \[1, 4, 7\] | Yes | `nums[0] + k = 1 + 3 = 4 = nums[1]  			nums[2] - k = 7 - 3 = 4 = nums[1]` | \[4, 4, 4\] | 2 |

Thus, `ans = [1, 2]`.

**Example 2:**

**Input:** nums = \[1,2,4\], k = 2, queries = \[\[0,2\],\[0,0\],\[1,2\]\]

**Output:** \[-1,0,1\]

**Explanation:**

One optimal set of operations:

| `i` | `[li, ri]` | `nums[li..ri]` | Possibility | Operations | Final<br> `nums[li..ri]` | `ans[i]` |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | \[0, 2\] | \[1, 2, 4\] | No | - | \[1, 2, 4\] | -1 |
| 1 | \[0, 0\] | \[1\] | Yes | Already equal | \[1\] | 0 |
| 2 | \[1, 2\] | \[2, 4\] | Yes | `nums[1] + k = 2 + 2 = 4 = nums[2]` | \[4, 4\] | 1 |

Thus, `ans = [-1, 0, 1]`.

**Constraints:**

- `1 <= n == nums.length <= 4 × 104`
- `1 <= nums[i] <= 109`​​​​​​​
- `1 <= k <= 109`
- `1 <= queries.length <= 4 × 104`
- `​​​​​​​queries[i] = [li, ri]`
- `0 <= li <= ri <= n - 1`

## Hints

- To make all elements in a subarray equal, they must all share the same remainder when divided by `k`.
- The problem is equivalent to making `nums[i] / k` equal for all elements in the subarray. The minimum operations to achieve this is to make them all equal to the median of these `nums[i] / k` values.
- To handle many queries efficiently, pre-process the array. Group elements by their remainder mod `k`. For each group, we need a data structure to find the median and sum of absolute differences for any given range.
- A Persistent Segment Tree can answer range median and range sum queries in logarithmic time, making it suitable for this problem.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: List[int], k: int, queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> minOperations(vector<int>& nums, int k, vector<vector<int>>& queries) {
        
    }
};
```
