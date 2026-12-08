---
id: "3002"
slug: "maximum-size-of-a-set-after-removals"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table"]
ac_rate: 44.02260426615727
likes: 18
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-size-of-a-set-after-removals/"
leetcode_com_url: "https://leetcode.com/problems/maximum-size-of-a-set-after-removals/"
---

# 3002. 移除后集合的最多元素数 / Maximum Size of a Set After Removals

## 中文题目

给你两个下标从 `0` 开始的整数数组 `nums1` 和 `nums2` ，它们的长度都是偶数`  n ` 。

你必须从 `nums1` 中移除 `n / 2` 个元素，同时从 `nums2` 中也移除 `n / 2` 个元素。移除之后，你将 `nums1` 和 `nums2` 中剩下的元素插入到集合 `s` 中。

返回集合 `s`可能的 **最多** 包含多少元素。

**示例 1：**

```
输入：nums1 = [1,2,1,2], nums2 = [1,1,1,1]
输出：2
解释：从 nums1 和 nums2 中移除两个 1 。移除后，数组变为 nums1 = [2,2] 和 nums2 = [1,1] 。因此，s = {1,2} 。
可以证明，在移除之后，集合 s 最多可以包含 2 个元素。
```

**示例 2：**

```
输入：nums1 = [1,2,3,4,5,6], nums2 = [2,3,2,3,2,3]
输出：5
解释：从 nums1 中移除 2、3 和 6 ，同时从 nums2 中移除两个 3 和一个 2 。移除后，数组变为 nums1 = [1,4,5] 和 nums2 = [2,3,2] 。因此，s = {1,2,3,4,5} 。
可以证明，在移除之后，集合 s 最多可以包含 5 个元素。 
```

**示例 3：**

```
输入：nums1 = [1,1,2,2,3,3], nums2 = [4,4,5,5,6,6]
输出：6
解释：从 nums1 中移除 1、2 和 3 ，同时从 nums2 中移除 4、5 和 6 。移除后，数组变为 nums1 = [1,2,3] 和 nums2 = [4,5,6] 。因此，s = {1,2,3,4,5,6} 。
可以证明，在移除之后，集合 s 最多可以包含 6 个元素。 
```

**提示：**

- `n == nums1.length == nums2.length`
- `1 <= n <= 2 * 104`
- `n`是偶数。
- `1 <= nums1[i], nums2[i] <= 109`

## English Statement

You are given two **0-indexed** integer arrays `nums1` and `nums2` of even length `n`.

You must remove `n / 2` elements from `nums1` and `n / 2` elements from `nums2`. After the removals, you insert the remaining elements of `nums1` and `nums2` into a set `s`.

Return *the **maximum** possible size of the set* `s`.

**Example 1:**

```
Input: nums1 = [1,2,1,2], nums2 = [1,1,1,1]
Output: 2
Explanation: We remove two occurences of 1 from nums1 and nums2. After the removals, the arrays become equal to nums1 = [2,2] and nums2 = [1,1]. Therefore, s = {1,2}.
It can be shown that 2 is the maximum possible size of the set s after the removals.
```

**Example 2:**

```
Input: nums1 = [1,2,3,4,5,6], nums2 = [2,3,2,3,2,3]
Output: 5
Explanation: We remove 2, 3, and 6 from nums1, as well as 2 and two occurrences of 3 from nums2. After the removals, the arrays become equal to nums1 = [1,4,5] and nums2 = [2,3,2]. Therefore, s = {1,2,3,4,5}.
It can be shown that 5 is the maximum possible size of the set s after the removals.
```

**Example 3:**

```
Input: nums1 = [1,1,2,2,3,3], nums2 = [4,4,5,5,6,6]
Output: 6
Explanation: We remove 1, 2, and 3 from nums1, as well as 4, 5, and 6 from nums2. After the removals, the arrays become equal to nums1 = [1,2,3] and nums2 = [4,5,6]. Therefore, s = {1,2,3,4,5,6}.
It can be shown that 6 is the maximum possible size of the set s after the removals.
```

**Constraints:**

- `n == nums1.length == nums2.length`
- `1 <= n <= 2 * 104`
- `n` is even.
- `1 <= nums1[i], nums2[i] <= 109`

## Hints

- Removing `n / 2` elements from each array is the same as keeping `n / 2 elements in each array.`
- Think of a greedy algorithm.
- For each array, we will greedily keep the elements that are only in that array. Once we run out of such elements, we will keep the elements that are common to both arrays.

## Similar Questions

- [两个数组的交集](https://leetcode.cn/problems/intersection-of-two-arrays/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maximumSetSize(self, nums1: List[int], nums2: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumSetSize(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```
