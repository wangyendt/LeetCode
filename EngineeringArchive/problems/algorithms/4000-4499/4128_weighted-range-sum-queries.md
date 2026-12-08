---
id: "4128"
slug: "weighted-range-sum-queries"
difficulty: "Hard"
category: "Algorithms"
tags: []
ac_rate: 65.0
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/weighted-range-sum-queries/"
leetcode_com_url: "https://leetcode.com/problems/weighted-range-sum-queries/"
---

# 4128. 查询子数组加权和 / Weighted Range Sum Queries

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个二维整数数组 `queries`。

按顺序处理这些查询：

- `[1, idxi, vali]`：将 `nums[idxi]` 设置为 `vali`。
- `[2, li, ri]`：计算从 `li` 到 `ri`（闭区间）的 **子数组** 的 **加权和** ：  
   `nums[li] + 2 * nums[li + 1] + ... + (ri - li + 1) * nums[ri]`。

返回一个整数数组，按顺序包含所有类型 2 查询的结果。

**子数组** 是数组中连续的 **非空** 元素序列。

**示例 1:**

**输入:** nums = \[1,2,3,4,5\], queries = \[\[2,0,2\],\[1,2,6\],\[2,1,3\],\[2,3,4\]\]

**输出:** \[14,26,14\]

**解释:**

| i | queries\[i\] | 操作 | nums | 结果 |
| --- | --- | --- | --- | --- |
| 0 | \[2, 0, 2\] | 1\*1 + 2\*2 + 3\*3 = 14 | \[1, 2, 3, 4, 5\] | 14 |
| 1 | \[1, 2, 6\] | 更新 nums\[2\] = 6 | \[1, 2, 6, 4, 5\] | - |
| 2 | \[2, 1, 3\] | 1\*2 + 2\*6 + 3\*4 = 26 | \[1, 2, 6, 4, 5\] | 26 |
| 3 | \[2, 3, 4\] | 1\*4 + 2\*5 = 14 | \[1, 2, 6, 4, 5\] | 14 |

因此，`answer = [14, 26, 14]`。

**示例 2:**

**输入:** nums = \[10,20\], queries = \[\[1,0,5\],\[1,1,15\]\]

**输出:** \[\]

**解释:**

| i | queries\[i\] | 操作 | nums | 结果 |
| --- | --- | --- | --- | --- |
| 0 | \[1, 0, 5\] | 更新 nums\[0\] = 5 | \[5, 20\] | - |
| 1 | \[1, 1, 15\] | 更新 nums\[1\] = 15 | \[5, 15\] | - |

因此，`answer = []`。

**示例 3:**

**输入:** nums = \[2,3,3,6\], queries = \[\[2,0,3\],\[2,3,3\],\[1,3,4\],\[2,0,3\],\[2,1,3\]\]

**输出:** \[41,6,33,21\]

**解释:**

| i | queries\[i\] | 操作 | nums | 结果 |
| --- | --- | --- | --- | --- |
| 0 | \[2, 0, 3\] | 1\*2 + 2\*3 + 3\*3 + 4\*6 = 41 | \[2, 3, 3, 6\] | 41 |
| 1 | \[2, 3, 3\] | 1\*6 = 6 | \[2, 3, 3, 6\] | 6 |
| 2 | \[1, 3, 4\] | 更新 nums\[3\] = 4 | \[2, 3, 3, 4\] | - |
| 3 | \[2, 0, 3\] | 1\*2 + 2\*3 + 3\*3 + 4\*4 = 33 | \[2, 3, 3, 4\] | 33 |
| 4 | \[2, 1, 3\] | 1\*3 + 2\*3 + 3\*4 = 21 | \[2, 3, 3, 4\] | 21 |

因此，`answer = [41, 6, 33, 21]`。

**提示:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= queries.length <= 105`
- `queries[i] = [1, idxi, vali]` 或 `queries[i] = [2, li, ri]`
- `0 <= idxi <= n - 1`
- `1 <= vali <= 105`
- `0 <= li <= ri <= n - 1`

## English Statement

You are given an integer array `nums` of length `n` and a 2D integer array `queries`.

Process the queries in order:

- `[1, idxi, vali]`: Set `nums[idxi]` to `vali`.
- `[2, li, ri]`: Calculate the **weighted sum** of the **subarray** from `li` to `ri` (inclusive):  
   `nums[li] + 2 * nums[li + 1] + ... + (ri - li + 1) * nums[ri]`.

Return an integer array containing the results of all type 2 queries in order.

**Example 1:**

**Input:** nums = \[1,2,3,4,5\], queries = \[\[2,0,2\],\[1,2,6\],\[2,1,3\],\[2,3,4\]\]

**Output:** \[14,26,14\]

**Explanation:**

| i | queries\[i\] | Action | nums | Result |
| --- | --- | --- | --- | --- |
| 0 | \[2, 0, 2\] | 1\*1 + 2\*2 + 3\*3 = 14 | \[1, 2, 3, 4, 5\] | 14 |
| 1 | \[1, 2, 6\] | Update nums\[2\] = 6 | \[1, 2, 6, 4, 5\] | - |
| 2 | \[2, 1, 3\] | 1\*2 + 2\*6 + 3\*4 = 26 | \[1, 2, 6, 4, 5\] | 26 |
| 3 | \[2, 3, 4\] | 1\*4 + 2\*5 = 14 | \[1, 2, 6, 4, 5\] | 14 |

Thus, `answer = [14, 26, 14]`.

**Example 2:**

**Input:** nums = \[10,20\], queries = \[\[1,0,5\],\[1,1,15\]\]

**Output:** \[\]

**Explanation:**

| i | queries\[i\] | Action | nums | Result |
| --- | --- | --- | --- | --- |
| 0 | \[1, 0, 5\] | Update nums\[0\] = 5 | \[5, 20\] | - |
| 1 | \[1, 1, 15\] | Update nums\[1\] = 15 | \[5, 15\] | - |

Thus, `answer = []`.

**Example 3:**

**Input:** nums = \[2,3,3,6\], queries = \[\[2,0,3\],\[2,3,3\],\[1,3,4\],\[2,0,3\],\[2,1,3\]\]

**Output:** \[41,6,33,21\]

**Explanation:**

| i | queries\[i\] | Action | nums | Result |
| --- | --- | --- | --- | --- |
| 0 | \[2, 0, 3\] | 1\*2 + 2\*3 + 3\*3 + 4\*6 = 41 | \[2, 3, 3, 6\] | 41 |
| 1 | \[2, 3, 3\] | 1\*6 = 6 | \[2, 3, 3, 6\] | 6 |
| 2 | \[1, 3, 4\] | Update nums\[3\] = 4 | \[2, 3, 3, 4\] | - |
| 3 | \[2, 0, 3\] | 1\*2 + 2\*3 + 3\*3 + 4\*4 = 33 | \[2, 3, 3, 4\] | 33 |
| 4 | \[2, 1, 3\] | 1\*3 + 2\*3 + 3\*4 = 21 | \[2, 3, 3, 4\] | 21 |

Thus, `answer = [41, 6, 33, 21]`.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= queries.length <= 105`
- `queries[i] = [1, idxi, vali]` or `queries[i] = [2, li, ri]`
- `0 <= idxi <= n - 1`
- `1 <= vali <= 105`
- `0 <= li <= ri <= n - 1`

## Hints

- Rewrite the contribution at index j as (j - l + 1) \* nums\[j\] = (j + 1) \* nums\[j\] - l \* nums\[j\].
- Maintain two Fenwick trees: one for nums\[j\] and one for (j + 1) \* nums\[j\]. Use their range sums to answer each weighted query.
- For an assignment at index idx, let delta = val - nums\[idx\]. Add delta to the first tree and (idx + 1) \* delta to the second, then update nums\[idx\].
- Use 64-bit integers for the sums and products.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> rangeWeightedSum(vector<int>& nums, vector<vector<int>>& queries) {
        
    }
};
```
