---
id: "321"
slug: "create-maximum-number"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","greedy","array","two-pointers","monotonic-stack"]
ac_rate: 43.38026963406805
likes: 635
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/create-maximum-number/"
leetcode_com_url: "https://leetcode.com/problems/create-maximum-number/"
---

# 321. 拼接最大数 / Create Maximum Number

## 中文题目

给你两个整数数组 `nums1` 和 `nums2`，它们的长度分别为 `m` 和 `n`。数组 `nums1` 和 `nums2` 分别代表两个数各位上的数字。同时你也会得到一个整数 `k`。

请你利用这两个数组中的数字创建一个长度为 `k <= m + n` 的最大数。同一数组中数字的相对顺序必须保持不变。

返回代表答案的长度为 `k` 的数组。

**示例 1：**

```
输入：nums1 = [3,4,6,5], nums2 = [9,1,2,5,8,3], k = 5
输出：[9,8,6,5,3]
```

**示例 2：**

```
输入：nums1 = [6,7], nums2 = [6,0,4], k = 5
输出：[6,7,6,0,4]
```

**示例 3：**

```
输入：nums1 = [3,9], nums2 = [8,9], k = 3
输出：[9,8,9]
```

**提示：**

- `m == nums1.length`
- `n == nums2.length`
- `1 <= m, n <= 500`
- `0 <= nums1[i], nums2[i] <= 9`
- `1 <= k <= m + n`
- `nums1` 和 `nums2` 没有前导 0。

## English Statement

You are given two integer arrays `nums1` and `nums2` of lengths `m` and `n` respectively. `nums1` and `nums2` represent the digits of two numbers. You are also given an integer `k`.

Create the maximum number of length `k <= m + n` from digits of the two numbers. The relative order of the digits from the same array must be preserved.

Return an array of the `k` digits representing the answer.

**Example 1:**

```
Input: nums1 = [3,4,6,5], nums2 = [9,1,2,5,8,3], k = 5
Output: [9,8,6,5,3]
```

**Example 2:**

```
Input: nums1 = [6,7], nums2 = [6,0,4], k = 5
Output: [6,7,6,0,4]
```

**Example 3:**

```
Input: nums1 = [3,9], nums2 = [8,9], k = 3
Output: [9,8,9]
```

**Constraints:**

- `m == nums1.length`
- `n == nums2.length`
- `1 <= m, n <= 500`
- `0 <= nums1[i], nums2[i] <= 9`
- `1 <= k <= m + n`
- `nums1` and `nums2` do not have leading zeros.

## Hints

_No hints available._

## Similar Questions

- [移掉 K 位数字](https://leetcode.cn/problems/remove-k-digits/) (Medium)
- [最大交换](https://leetcode.cn/problems/maximum-swap/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxNumber(self, nums1: list[int], nums2: list[int], k: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> maxNumber(vector<int>& nums1, vector<int>& nums2, int k) {
        
    }
};
```
