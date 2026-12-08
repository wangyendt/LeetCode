---
id: "2040"
slug: "kth-smallest-product-of-two-sorted-arrays"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","binary-search"]
ac_rate: 49.43261746225265
likes: 90
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/kth-smallest-product-of-two-sorted-arrays/"
leetcode_com_url: "https://leetcode.com/problems/kth-smallest-product-of-two-sorted-arrays/"
---

# 2040. 两个有序数组的第 K 小乘积 / Kth Smallest Product of Two Sorted Arrays

## 中文题目

给你两个 **从小到大排好序** 且下标从 **0** 开始的整数数组 `nums1` 和 `nums2` 以及一个整数 `k` ，请你返回第 `k` （从 **1** 开始编号）小的 `nums1[i] * nums2[j]` 的乘积，其中 `0 <= i < nums1.length` 且 `0 <= j < nums2.length` 。

**示例 1：**

```
输入：nums1 = [2,5], nums2 = [3,4], k = 2
输出：8
解释：第 2 小的乘积计算如下：
- nums1[0] * nums2[0] = 2 * 3 = 6
- nums1[0] * nums2[1] = 2 * 4 = 8
第 2 小的乘积为 8 。
```

**示例 2：**

```
输入：nums1 = [-4,-2,0,3], nums2 = [2,4], k = 6
输出：0
解释：第 6 小的乘积计算如下：
- nums1[0] * nums2[1] = (-4) * 4 = -16
- nums1[0] * nums2[0] = (-4) * 2 = -8
- nums1[1] * nums2[1] = (-2) * 4 = -8
- nums1[1] * nums2[0] = (-2) * 2 = -4
- nums1[2] * nums2[0] = 0 * 2 = 0
- nums1[2] * nums2[1] = 0 * 4 = 0
第 6 小的乘积为 0 。
```

**示例 3：**

```
输入：nums1 = [-2,-1,0,1,2], nums2 = [-3,-1,2,4,5], k = 3
输出：-6
解释：第 3 小的乘积计算如下：
- nums1[0] * nums2[4] = (-2) * 5 = -10
- nums1[0] * nums2[3] = (-2) * 4 = -8
- nums1[4] * nums2[0] = 2 * (-3) = -6
第 3 小的乘积为 -6 。
```

**提示：**

- `1 <= nums1.length, nums2.length <= 5 * 104`
- `-105 <= nums1[i], nums2[j] <= 105`
- `1 <= k <= nums1.length * nums2.length`
- `nums1` 和 `nums2` 都是从小到大排好序的。

## English Statement

Given two **sorted 0-indexed** integer arrays `nums1` and `nums2` as well as an integer `k`, return *the* `kth` *(**1-based**) smallest product of* `nums1[i] * nums2[j]` *where* `0 <= i < nums1.length` *and* `0 <= j < nums2.length`.

**Example 1:**

```
Input: nums1 = [2,5], nums2 = [3,4], k = 2
Output: 8
Explanation: The 2 smallest products are:
- nums1[0] * nums2[0] = 2 * 3 = 6
- nums1[0] * nums2[1] = 2 * 4 = 8
The 2nd smallest product is 8.
```

**Example 2:**

```
Input: nums1 = [-4,-2,0,3], nums2 = [2,4], k = 6
Output: 0
Explanation: The 6 smallest products are:
- nums1[0] * nums2[1] = (-4) * 4 = -16
- nums1[0] * nums2[0] = (-4) * 2 = -8
- nums1[1] * nums2[1] = (-2) * 4 = -8
- nums1[1] * nums2[0] = (-2) * 2 = -4
- nums1[2] * nums2[0] = 0 * 2 = 0
- nums1[2] * nums2[1] = 0 * 4 = 0
The 6th smallest product is 0.
```

**Example 3:**

```
Input: nums1 = [-2,-1,0,1,2], nums2 = [-3,-1,2,4,5], k = 3
Output: -6
Explanation: The 3 smallest products are:
- nums1[0] * nums2[4] = (-2) * 5 = -10
- nums1[0] * nums2[3] = (-2) * 4 = -8
- nums1[4] * nums2[0] = 2 * (-3) = -6
The 3rd smallest product is -6.
```

**Constraints:**

- `1 <= nums1.length, nums2.length <= 5 * 104`
- `-105 <= nums1[i], nums2[j] <= 105`
- `1 <= k <= nums1.length * nums2.length`
- `nums1` and `nums2` are sorted.

## Hints

- Can we split this problem into four cases depending on the sign of the numbers?
- Can we binary search the value?

## Similar Questions

- [查找和最小的 K 对数字](https://leetcode.cn/problems/find-k-pairs-with-smallest-sums/) (Medium)
- [数组中的 k-diff 数对](https://leetcode.cn/problems/k-diff-pairs-in-an-array/) (Medium)
- [预算内的最多机器人数目](https://leetcode.cn/problems/maximum-number-of-robots-within-budget/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def kthSmallestProduct(self, nums1: List[int], nums2: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long kthSmallestProduct(vector<int>& nums1, vector<int>& nums2, long long k) {
        
    }
};
```
