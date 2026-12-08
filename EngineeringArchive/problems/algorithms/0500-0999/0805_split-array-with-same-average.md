---
id: "805"
slug: "split-array-with-same-average"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","hash-table","math","dynamic-programming","bitmask","meet-in-the-middle"]
ac_rate: 42.540709011816865
likes: 325
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/split-array-with-same-average/"
leetcode_com_url: "https://leetcode.com/problems/split-array-with-same-average/"
---

# 805. 数组的均值分割 / Split Array With Same Average

## 中文题目

给定你一个整数数组 `nums`

我们要将 `nums` 数组中的每个元素移动到 `A` 数组 或者 `B` 数组中，使得 `A` 数组和 `B` 数组不为空，并且 `average(A) == average(B)` 。

如果可以完成则返回`true` ， 否则返回 `false` 。

**注意：**对于数组 `arr` ,  `average(arr)` 是 `arr` 的所有元素的和除以 `arr` 长度。

**示例 1:**

```
输入: nums = [1,2,3,4,5,6,7,8]
输出: true
解释: 我们可以将数组分割为 [1,4,5,8] 和 [2,3,6,7], 他们的平均值都是4.5。
```

**示例 2:**

```
输入: nums = [3,1]
输出: false
```

**提示:**

- `1 <= nums.length <= 30`
- `0 <= nums[i] <= 104`

## English Statement

You are given an integer array `nums`.

You should move each element of `nums` into one of the two arrays `A` and `B` such that `A` and `B` are non-empty, and `average(A) == average(B)`.

Return `true` if it is possible to achieve that and `false` otherwise.

**Note** that for an array `arr`, `average(arr)` is the sum of all the elements of `arr` over the length of `arr`.

**Example 1:**

```
Input: nums = [1,2,3,4,5,6,7,8]
Output: true
Explanation: We can split the array into [1,4,5,8] and [2,3,6,7], and both of them have an average of 4.5.
```

**Example 2:**

```
Input: nums = [3,1]
Output: false
```

**Constraints:**

- `1 <= nums.length <= 30`
- `0 <= nums[i] <= 104`

## Hints

_No hints available._

## Similar Questions

- [将数组分成两个数组并最小化数组和的差](https://leetcode.cn/problems/partition-array-into-two-arrays-to-minimize-sum-difference/) (Hard)
- [最小平均差](https://leetcode.cn/problems/minimum-average-difference/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def splitArraySameAverage(self, nums: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool splitArraySameAverage(vector<int>& nums) {
        
    }
};
```
