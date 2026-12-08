---
id: "3424"
slug: "minimum-cost-to-make-arrays-identical"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 56.363278171788814
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-make-arrays-identical/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-make-arrays-identical/"
---

# 3424. 将数组变相同的最小代价 / Minimum Cost to Make Arrays Identical

## 中文题目

给你两个长度都为 `n` 的整数数组 `arr` 和 `brr` 以及一个整数 `k` 。你可以对 `arr` 执行以下操作任意次：

- 将 `arr` 分割成若干个 **连续的** 子数组，并将这些子数组按任意顺序重新排列。这个操作的代价为 `k` 。
- 选择 `arr` 中的任意一个元素，将它增加或者减少一个正整数 `x` 。这个操作的代价为 `x` 。

请你返回将 `arr` 变为 `brr` 的 **最小** 总代价。

**子数组** 是一个数组中一段连续 **非空** 的元素序列。

**示例 1：**

**输入：**arr = \[-7,9,5\], brr = \[7,-2,-5\], k = 2

**输出：**13

**解释：**

- 将 `arr` 分割成两个连续子数组：`[-7]` 和 `[9, 5]` 然后将它们重新排列成 `[9, 5, -7]` ，代价为 2 。
- 将 `arr[0]` 减小 2 ，数组变为 `[7, 5, -7]` ，操作代价为 2 。
- 将 `arr[1]` 减小 7 ，数组变为 `[7, -2, -7]` ，操作代价为 7 。
- 将 `arr[2]` 增加 2 ，数组变为 `[7, -2, -5]` ，操作代价为 2 。

将两个数组变相等的总代价为 `2 + 2 + 7 + 2 = 13` 。

**示例 2：**

**输入：**arr = \[2,1\], brr = \[2,1\], k = 0

**输出：**0

**解释：**

由于数组已经相等，不需要进行任何操作，所以总代价为 0 。

**提示：**

- `1 <= arr.length == brr.length <= 105`
- `0 <= k <= 2 * 1010`
- `-105 <= arr[i] <= 105`
- `-105 <= brr[i] <= 105`

## English Statement

You are given two integer arrays `arr` and `brr` of length `n`, and an integer `k`. You can perform the following operations on `arr` *any* number of times:

- Split `arr` into *any* number of **contiguous** subarrays and rearrange these subarrays in *any order*. This operation has a fixed cost of `k`.
- Choose any element in `arr` and add or subtract a positive integer `x` to it. The cost of this operation is `x`.

Return the **minimum** total cost to make `arr` **equal** to `brr`.

**Example 1:**

**Input:** arr = \[-7,9,5\], brr = \[7,-2,-5\], k = 2

**Output:** 13

**Explanation:**

- Split `arr` into two contiguous subarrays: `[-7]` and `[9, 5]` and rearrange them as `[9, 5, -7]`, with a cost of 2.
- Subtract 2 from element `arr[0]`. The array becomes `[7, 5, -7]`. The cost of this operation is 2.
- Subtract 7 from element `arr[1]`. The array becomes `[7, -2, -7]`. The cost of this operation is 7.
- Add 2 to element `arr[2]`. The array becomes `[7, -2, -5]`. The cost of this operation is 2.

The total cost to make the arrays equal is `2 + 2 + 7 + 2 = 13`.

**Example 2:**

**Input:** arr = \[2,1\], brr = \[2,1\], k = 0

**Output:** 0

**Explanation:**

Since the arrays are already equal, no operations are needed, and the total cost is 0.

**Constraints:**

- `1 <= arr.length == brr.length <= 105`
- `0 <= k <= 2 * 1010`
- `-105 <= arr[i] <= 105`
- `-105 <= brr[i] <= 105`

## Hints

- What does Operation 1 (rearranging subarrays) actually accomplish?
- Calculate `sum(abs(arr[i] - brr[i]))` if you do not use Operation 1.
- Calculate `sum(abs(arr[i] - brr[i]))` after sorting both arrays if you use Operation 1.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, arr: List[int], brr: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minCost(vector<int>& arr, vector<int>& brr, long long k) {
        
    }
};
```
