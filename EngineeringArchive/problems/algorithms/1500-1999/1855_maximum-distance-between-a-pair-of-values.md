---
id: "1855"
slug: "maximum-distance-between-a-pair-of-values"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","binary-search"]
ac_rate: 60.137175937578654
likes: 105
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-distance-between-a-pair-of-values/"
leetcode_com_url: "https://leetcode.com/problems/maximum-distance-between-a-pair-of-values/"
---

# 1855. 下标对中的最大距离 / Maximum Distance Between a Pair of Values

## 中文题目

给你两个 **非递增** 的整数数组 `nums1`​​​​​​ 和 `nums2`​​​​​​ ，数组下标均 **从 0 开始** 计数。

下标对 `(i, j)` 中 `0 <= i < nums1.length` 且 `0 <= j < nums2.length` 。如果该下标对同时满足 `i <= j` 且 `nums1[i] <= nums2[j]` ，则称之为 **有效** 下标对，该下标对的 **距离** 为 `j - i`​​ 。​​

返回所有 **有效** 下标对 `(i, j)` 中的 **最大距离** 。如果不存在有效下标对，返回 `0` 。

一个数组 `arr` ，如果每个 `1 <= i < arr.length` 均有 `arr[i-1] >= arr[i]` 成立，那么该数组是一个 **非递增** 数组。

**示例 1：**

```
输入：nums1 = [55,30,5,4,2], nums2 = [100,20,10,10,5]
输出：2
解释：有效下标对是 (0,0), (2,2), (2,3), (2,4), (3,3), (3,4) 和 (4,4) 。
最大距离是 2 ，对应下标对 (2,4) 。
```

**示例 2：**

```
输入：nums1 = [2,2,2], nums2 = [10,10,1]
输出：1
解释：有效下标对是 (0,0), (0,1) 和 (1,1) 。
最大距离是 1 ，对应下标对 (0,1) 。
```

**示例 3：**

```
输入：nums1 = [30,29,19,5], nums2 = [25,25,25,25,25]
输出：2
解释：有效下标对是 (2,2), (2,3), (2,4), (3,3) 和 (3,4) 。
最大距离是 2 ，对应下标对 (2,4) 。
```

**提示：**

- `1 <= nums1.length <= 105`
- `1 <= nums2.length <= 105`
- `1 <= nums1[i], nums2[j] <= 105`
- `nums1` 和 `nums2` 都是 **非递增** 数组

## English Statement

You are given two **non-increasing 0-indexed** integer arrays `nums1`​​​​​​ and `nums2`​​​​​​.

A pair of indices `(i, j)`, where `0 <= i < nums1.length` and `0 <= j < nums2.length`, is **valid** if both `i <= j` and `nums1[i] <= nums2[j]`. The **distance** of the pair is `j - i`​​​​.

Return *the **maximum distance** of any **valid** pair* `(i, j)`*. If there are no valid pairs, return* `0`.

An array `arr` is **non-increasing** if `arr[i-1] >= arr[i]` for every `1 <= i < arr.length`.

**Example 1:**

```
Input: nums1 = [55,30,5,4,2], nums2 = [100,20,10,10,5]
Output: 2
Explanation: The valid pairs are (0,0), (2,2), (2,3), (2,4), (3,3), (3,4), and (4,4).
The maximum distance is 2 with pair (2,4).
```

**Example 2:**

```
Input: nums1 = [2,2,2], nums2 = [10,10,1]
Output: 1
Explanation: The valid pairs are (0,0), (0,1), and (1,1).
The maximum distance is 1 with pair (0,1).
```

**Example 3:**

```
Input: nums1 = [30,29,19,5], nums2 = [25,25,25,25,25]
Output: 2
Explanation: The valid pairs are (2,2), (2,3), (2,4), (3,3), and (3,4).
The maximum distance is 2 with pair (2,4).
```

**Constraints:**

- `1 <= nums1.length, nums2.length <= 105`
- `1 <= nums1[i], nums2[j] <= 105`
- Both `nums1` and `nums2` are **non-increasing**.

## Hints

- Since both arrays are sorted in a non-increasing way, this means that for each value in the first array, we can find the farthest value larger than or equal to it using binary search.
- There is another solution using a two pointers approach. Since the first array is non-increasing, the farthest `j` such that `nums2[j] ≥ nums1[i]` is at least as far as the farthest `j` such that `nums2[j] ≥ nums1[i-1]`

## Similar Questions

- [两栋颜色不同且距离最远的房子](https://leetcode.cn/problems/two-furthest-houses-with-different-colors/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maxDistance(self, nums1: list[int], nums2: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxDistance(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```
