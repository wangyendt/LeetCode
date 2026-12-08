---
id: "3868"
slug: "minimum-cost-to-equalize-arrays-using-swaps"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","counting"]
ac_rate: 54.775880469583775
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-equalize-arrays-using-swaps/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-equalize-arrays-using-swaps/"
---

# 3868. 通过交换使数组相等的最小花费 / Minimum Cost to Equalize Arrays Using Swaps

## 中文题目

给你两个大小为 `n` 的整数数组 `nums1` 和 `nums2`。

你可以对这两个数组执行以下两种操作任意次：

- **在同一个数组内交换**：选择两个下标 `i` 和 `j`。然后，选择交换 `nums1[i]` 和 `nums1[j]`，或者交换 `nums2[i]` 和 `nums2[j]`。此操作是 **免费的**。
- **在两个数组之间交换**：选择一个下标 `i`。然后，交换 `nums1[i]` 和 `nums2[i]`。此操作 **花费为 1**。

返回一个整数，表示使 `nums1` 和 `nums2` **相同** 的 **最小花费**。如果不可能做到，返回 -1。

**示例 1：**

**输入：** nums1 = \[10,20\], nums2 = \[20,10\]

**输出：** 0

**解释：**

- 交换 `nums2[0] = 20` 和 `nums2[1] = 10`。

  - `nums2` 变为 `[10, 20]`。
  - 此操作是免费的。
- `nums1` 和 `nums2` 现在相同。花费为 0。

**示例 2：**

**输入：** nums1 = \[10,10\], nums2 = \[20,20\]

**输出：** 1

**解释：**

- 交换 `nums1[0] = 10` 和 `nums2[0] = 20`。

  - `nums1` 变为 `[20, 10]`。
  - `nums2` 变为 `[10, 20]`。
  - 此操作花费 1。
- 交换 `nums2[0] = 10` 和 `nums2[1] = 20`。

  - `nums2` 变为 `[20, 10]`。
  - 此操作是免费的。
- `nums1` 和 `nums2` 现在相同。花费为 1。

**示例 3：**

**输入：** nums1 = \[10,20\], nums2 = \[30,40\]

**输出：** -1

**解释：**

不可能使两个数组相同。因此，答案为 -1。

**提示：**

- `2 <= n == nums1.length == nums2.length <= 8 * 104`
- `1 <= nums1[i], nums2[i] <= 8 * 104`

## English Statement

You are given two integer arrays `nums1` and `nums2` of size `n`.

You can perform the following two operations any number of times on these two arrays:

- **Swap within the same array**: Choose two indices `i` and `j`. Then, choose either to swap `nums1[i]` and `nums1[j]`, or `nums2[i]` and `nums2[j]`. This operation is **free of charge**.
- **Swap between two arrays**: Choose an index `i`. Then, swap `nums1[i]` and `nums2[i]`. This operation **incurs a cost of 1**.

Return an integer denoting the **minimum cost** to make `nums1` and `nums2` **identical**. If this is not possible, return -1.

**Example 1:**

**Input:** nums1 = \[10,20\], nums2 = \[20,10\]

**Output:** 0

**Explanation:**

- Swap `nums2[0] = 20` and `nums2[1] = 10`.

  - `nums2` becomes `[10, 20]`.
  - This operation is free of charge.
- `nums1` and `nums2` are now identical. The cost is 0.

**Example 2:**

**Input:** nums1 = \[10,10\], nums2 = \[20,20\]

**Output:** 1

**Explanation:**

- Swap `nums1[0] = 10` and `nums2[0] = 20`.

  - `nums1` becomes `[20, 10]`.
  - `nums2` becomes `[10, 20]`.
  - This operation costs 1.
- Swap `nums2[0] = 10` and `nums2[1] = 20`.

  - `nums2` becomes `[20, 10]`.
  - This operation is free of charge.
- `nums1` and `nums2` are now identical. The cost is 1.

**Example 3:**

**Input:** nums1 = \[10,20\], nums2 = \[30,40\]

**Output:** -1

**Explanation:**

It is impossible to make the two arrays identical. Therefore, the answer is -1.

**Constraints:**

- `2 <= n == nums1.length == nums2.length <= 8 * 104`
- `1 <= nums1[i], nums2[i] <= 8 * 104`

## Hints

- Since swaps inside the same array are free, positions do not matter; only frequencies matter.
- Let `cnt1[v]` and `cnt2[v]` be frequencies. If `cnt1[v] + cnt2[v]` is odd for any `v`, return `-1`.
- Let `diff[v] = abs(cnt1[v] - cnt2[v])`. Each cross swap fixes two mismatches, so minimum cost = `sum(diff[v]) / 4`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, nums1: list[int], nums2: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minCost(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```
