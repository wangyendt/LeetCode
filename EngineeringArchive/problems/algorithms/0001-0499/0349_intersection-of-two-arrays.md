---
id: "349"
slug: "intersection-of-two-arrays"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","two-pointers","binary-search","sorting"]
ac_rate: 75.07341738401767
likes: 1036
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/intersection-of-two-arrays/"
leetcode_com_url: "https://leetcode.com/problems/intersection-of-two-arrays/"
---

# 349. 两个数组的交集 / Intersection of Two Arrays

## 中文题目

给定两个数组 `nums1` 和 `nums2` ，返回 *它们的 交集* 。输出结果中的每个元素一定是 **唯一** 的。我们可以 **不考虑输出结果的顺序** 。

**示例 1：**

```
输入：nums1 = [1,2,2,1], nums2 = [2,2]
输出：[2]
```

**示例 2：**

```
输入：nums1 = [4,9,5], nums2 = [9,4,9,8,4]
输出：[9,4]
解释：[4,9] 也是可通过的
```

**提示：**

- `1 <= nums1.length, nums2.length <= 1000`
- `0 <= nums1[i], nums2[i] <= 1000`

## English Statement

Given two integer arrays `nums1` and `nums2`, return *an array of their intersection*. Each element in the result must be **unique** and you may return the result in **any order**.

**Example 1:**

```
Input: nums1 = [1,2,2,1], nums2 = [2,2]
Output: [2]
```

**Example 2:**

```
Input: nums1 = [4,9,5], nums2 = [9,4,9,8,4]
Output: [9,4]
Explanation: [4,9] is also accepted.
```

**Constraints:**

- `1 <= nums1.length, nums2.length <= 1000`
- `0 <= nums1[i], nums2[i] <= 1000`

## Hints

_No hints available._

## Similar Questions

- [两个数组的交集 II](https://leetcode.cn/problems/intersection-of-two-arrays-ii/) (Easy)
- [三个有序数组的交集](https://leetcode.cn/problems/intersection-of-three-sorted-arrays/) (Easy)
- [找出两数组的不同](https://leetcode.cn/problems/find-the-difference-of-two-arrays/) (Easy)
- [统计出现过一次的公共字符串](https://leetcode.cn/problems/count-common-words-with-one-occurrence/) (Easy)
- [在两个数组的区间中选取数字](https://leetcode.cn/problems/choose-numbers-from-two-arrays-in-range/) (Hard)
- [多个数组求交集](https://leetcode.cn/problems/intersection-of-multiple-arrays/) (Easy)
- [最小公共值](https://leetcode.cn/problems/minimum-common-value/) (Easy)
- [移除后集合的最多元素数](https://leetcode.cn/problems/maximum-size-of-a-set-after-removals/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> intersection(vector<int>& nums1, vector<int>& nums2) {
        
    }
};
```
