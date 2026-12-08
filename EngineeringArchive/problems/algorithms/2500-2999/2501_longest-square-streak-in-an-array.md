---
id: "2501"
slug: "longest-square-streak-in-an-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","binary-search","dynamic-programming","sorting"]
ac_rate: 44.89047232706621
likes: 28
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-square-streak-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/longest-square-streak-in-an-array/"
---

# 2501. 数组中最长的方波 / Longest Square Streak in an Array

## 中文题目

给你一个整数数组 `nums` 。如果 `nums` 的子序列满足下述条件，则认为该子序列是一个 **方波** ：

- 子序列的长度至少为 `2` ，并且
- 将子序列从小到大排序 **之后** ，除第一个元素外，每个元素都是前一个元素的 **平方** 。

返回 `nums` 中 **最长方波** 的长度，如果不存在 **方波** 则返回 `-1` 。

**子序列** 也是一个数组，可以由另一个数组删除一些或不删除元素且不改变剩余元素的顺序得到。

**示例 1 ：**

```
输入：nums = [4,3,6,16,8,2]
输出：3
解释：选出子序列 [4,16,2] 。排序后，得到 [2,4,16] 。
- 4 = 2 * 2.
- 16 = 4 * 4.
因此，[4,16,2] 是一个方波.
可以证明长度为 4 的子序列都不是方波。
```

**示例 2 ：**

```
输入：nums = [2,3,5,6,7]
输出：-1
解释：nums 不存在方波，所以返回 -1 。
```

**提示：**

- `2 <= nums.length <= 105`
- `2 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`. A subsequence of `nums` is called a **square streak** if:

- The length of the subsequence is at least `2`, and
- **after** sorting the subsequence, each element (except the first element) is the **square** of the previous number.

Return *the length of the **longest square streak** in* `nums`*, or return* `-1` *if there is no **square streak**.*

A **subsequence** is an array that can be derived from another array by deleting some or no elements without changing the order of the remaining elements.

**Example 1:**

```
Input: nums = [4,3,6,16,8,2]
Output: 3
Explanation: Choose the subsequence [4,16,2]. After sorting it, it becomes [2,4,16].
- 4 = 2 * 2.
- 16 = 4 * 4.
Therefore, [4,16,2] is a square streak.
It can be shown that every subsequence of length 4 is not a square streak.
```

**Example 2:**

```
Input: nums = [2,3,5,6,7]
Output: -1
Explanation: There is no square streak in nums so return -1.
```

**Constraints:**

- `2 <= nums.length <= 105`
- `2 <= nums[i] <= 105`

## Hints

- With the constraints, the length of the longest square streak possible is 5.
- Store the elements of nums in a set to quickly check if it exists.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestSquareStreak(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestSquareStreak(vector<int>& nums) {
        
    }
};
```
