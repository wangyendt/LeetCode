---
id: "350"
slug: "intersection-of-two-arrays-ii"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","two-pointers","binary-search","sorting"]
ac_rate: 59.1493369333443
likes: 1156
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/intersection-of-two-arrays-ii/"
leetcode_com_url: "https://leetcode.com/problems/intersection-of-two-arrays-ii/"
---

# 350. 两个数组的交集 II / Intersection of Two Arrays II

## 中文题目

给你两个整数数组 `nums1` 和 `nums2` ，请你以数组形式返回两数组的交集。返回结果中每个元素出现的次数，应与元素在两个数组中都出现的次数一致（如果出现次数不一致，则考虑取较小值）。可以不考虑输出结果的顺序。

**示例 1：**

```
输入：nums1 = [1,2,2,1], nums2 = [2,2]
输出：[2,2]
```

**示例 2:**

```
输入：nums1 = [4,9,5], nums2 = [9,4,9,8,4]
输出：[4,9]
```

**提示：**

- `1 <= nums1.length, nums2.length <= 1000`
- `0 <= nums1[i], nums2[i] <= 1000`

****进阶**：**

- 如果给定的数组已经排好序呢？你将如何优化你的算法？
- 如果 `nums1` 的大小比 `nums2` 小，哪种方法更优？
- 如果 `nums2` 的元素存储在磁盘上，内存是有限的，并且你不能一次加载所有的元素到内存中，你该怎么办？

## English Statement

Given two integer arrays `nums1` and `nums2`, return *an array of their intersection*. Each element in the result must appear as many times as it shows in both arrays and you may return the result in **any order**.

**Example 1:**

```
Input: nums1 = [1,2,2,1], nums2 = [2,2]
Output: [2,2]
```

**Example 2:**

```
Input: nums1 = [4,9,5], nums2 = [9,4,9,8,4]
Output: [4,9]
Explanation: [9,4] is also accepted.
```

**Constraints:**

- `1 <= nums1.length, nums2.length <= 1000`
- `0 <= nums1[i], nums2[i] <= 1000`

**Follow up:**

- What if the given array is already sorted? How would you optimize your algorithm?
- What if `nums1`'s size is small compared to `nums2`'s size? Which algorithm is better?
- What if elements of `nums2` are stored on disk, and the memory is limited such that you cannot load all elements into the memory at once?

## Hints

_No hints available._

## Similar Questions

- [两个数组的交集](https://leetcode.cn/problems/intersection-of-two-arrays/) (Easy)
- [查找共用字符](https://leetcode.cn/problems/find-common-characters/) (Easy)
- [找出两数组的不同](https://leetcode.cn/problems/find-the-difference-of-two-arrays/) (Easy)
- [在两个数组的区间中选取数字](https://leetcode.cn/problems/choose-numbers-from-two-arrays-in-range/) (Hard)
- [多个数组求交集](https://leetcode.cn/problems/intersection-of-multiple-arrays/) (Easy)
- [最小公共值](https://leetcode.cn/problems/minimum-common-value/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> intersect(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```
