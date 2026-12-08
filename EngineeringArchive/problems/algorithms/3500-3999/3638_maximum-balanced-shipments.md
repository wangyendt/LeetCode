---
id: "3638"
slug: "maximum-balanced-shipments"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","array","dynamic-programming","monotonic-stack"]
ac_rate: 61.998247151621385
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-balanced-shipments/"
leetcode_com_url: "https://leetcode.com/problems/maximum-balanced-shipments/"
---

# 3638. 平衡装运的最大数量 / Maximum Balanced Shipments

## 中文题目

给你一个长度为 `n` 的整数数组 `weight`，表示按直线排列的 `n` 个包裹的重量。**装运** 定义为包裹的一个连续子数组。如果一个装运满足以下条件，则称其为 **平衡装运**：**最后一个包裹的重量** **严格小于** 该装运中所有包裹中 **最大重量** 。

选择若干个 **不重叠** 的连续平衡装运，并满足 **每个包裹最多出现在一次装运中**（部分包裹可以不被装运）。

返回 **可以形成的平衡装运的最大数量** 。

**示例 1:**

**输入:** weight = \[2,5,1,4,3\]

**输出:** 2

**解释:**

我们可以形成最多两个平衡装运：

- 装运 1: `[2, 5, 1]`

  - 包裹的最大重量 = 5
  - 最后一个包裹的重量 = 1，严格小于 5，因此这是平衡装运。
- 装运 2: `[4, 3]`

  - 包裹的最大重量 = 4
  - 最后一个包裹的重量 = 3，严格小于 4，因此这是平衡装运。

无法通过其他方式划分包裹获得超过两个平衡装运，因此答案是 2。

**示例 2:**

**输入:** weight = \[4,4\]

**输出:** 0

**解释:**

在这种情况下无法形成平衡装运：

- 装运 `[4, 4]` 的最大重量为 4，而最后一个包裹的重量也是 4，不严格小于最大重量，因此不是平衡的。
- 单个包裹的装运 `[4]` 中，最后一个包裹的重量等于最大重量，因此也不是平衡的。

由于无法形成任何平衡装运，答案是 0。

**提示:**

- `2 <= n <= 105`
- `1 <= weight[i] <= 109`

## English Statement

You are given an integer array `weight` of length `n`, representing the weights of `n` parcels arranged in a straight line. A **shipment** is defined as a contiguous subarray of parcels. A shipment is considered **balanced** if the weight of the **last parcel** is **strictly less** than the **maximum weight** among all parcels in that shipment.

Select a set of **non-overlapping**, contiguous, balanced shipments such that **each parcel appears in at most one shipment** (parcels may remain unshipped).

Return the **maximum possible number** of balanced shipments that can be formed.

**Example 1:**

**Input:** weight = \[2,5,1,4,3\]

**Output:** 2

**Explanation:**

We can form the maximum of two balanced shipments as follows:

- Shipment 1: `[2, 5, 1]`

  - Maximum parcel weight = 5
  - Last parcel weight = 1, which is strictly less than 5. Thus, it's balanced.
- Shipment 2: `[4, 3]`

  - Maximum parcel weight = 4
  - Last parcel weight = 3, which is strictly less than 4. Thus, it's balanced.

It is impossible to partition the parcels to achieve more than two balanced shipments, so the answer is 2.

**Example 2:**

**Input:** weight = \[4,4\]

**Output:** 0

**Explanation:**

No balanced shipment can be formed in this case:

- A shipment `[4, 4]` has maximum weight 4 and the last parcel's weight is also 4, which is not strictly less. Thus, it's not balanced.
- Single-parcel shipments `[4]` have the last parcel weight equal to the maximum parcel weight, thus not balanced.

As there is no way to form even one balanced shipment, the answer is 0.

**Constraints:**

- `2 <= n <= 105`
- `1 <= weight[i] <= 109`

## Hints

- Use a monotonic stack to find for each end index `i` the nearest previous index `j` with `weight[j] > weight[i]` (set `j = -1` if none).
- Then set `dp[i] = best[j] + 1` (using `best[-1] = 0`), and update `best[i] = max(best[i-1], dp[i])`; the result is `best[n-1]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxBalancedShipments(self, weight: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxBalancedShipments(vector<int>& weight) {
        
    }
};
```
