---
id: "1218"
slug: "longest-arithmetic-subsequence-of-given-difference"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","dynamic-programming"]
ac_rate: 49.27756762137717
likes: 355
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-arithmetic-subsequence-of-given-difference/"
leetcode_com_url: "https://leetcode.com/problems/longest-arithmetic-subsequence-of-given-difference/"
---

# 1218. 最长定差子序列 / Longest Arithmetic Subsequence of Given Difference

## 中文题目

给你一个整数数组 `arr` 和一个整数 `difference`，请你找出并返回 `arr` 中最长等差子序列的长度，该子序列中相邻元素之间的差等于 `difference` 。

**子序列** 是指在不改变其余元素顺序的情况下，通过删除一些元素或不删除任何元素而从 `arr` 派生出来的序列。

**示例 1：**

```
输入：arr = [1,2,3,4], difference = 1
输出：4
解释：最长的等差子序列是 [1,2,3,4]。
```

**示例 2：**

```
输入：arr = [1,3,5,7], difference = 1
输出：1
解释：最长的等差子序列是任意单个元素。
```

**示例 3：**

```
输入：arr = [1,5,7,8,5,3,4,2,1], difference = -2
输出：4
解释：最长的等差子序列是 [7,5,3,1]。
```

**提示：**

- `1 <= arr.length <= 105`
- `-104 <= arr[i], difference <= 104`

## English Statement

Given an integer array `arr` and an integer `difference`, return the length of the longest subsequence in `arr` which is an arithmetic sequence such that the difference between adjacent elements in the subsequence equals `difference`.

A **subsequence** is a sequence that can be derived from `arr` by deleting some or no elements without changing the order of the remaining elements.

**Example 1:**

```
Input: arr = [1,2,3,4], difference = 1
Output: 4
Explanation: The longest arithmetic subsequence is [1,2,3,4].
```

**Example 2:**

```
Input: arr = [1,3,5,7], difference = 1
Output: 1
Explanation: The longest arithmetic subsequence is any single element.
```

**Example 3:**

```
Input: arr = [1,5,7,8,5,3,4,2,1], difference = -2
Output: 4
Explanation: The longest arithmetic subsequence is [7,5,3,1].
```

**Constraints:**

- `1 <= arr.length <= 105`
- `-104 <= arr[i], difference <= 104`

## Hints

- Use dynamic programming.
- Let dp\[i\] be the maximum length of a subsequence of the given difference whose last element is i.
- dp\[i\] = 1 + dp\[i-k\]

## Similar Questions

- [摧毁一系列目标](https://leetcode.cn/problems/destroy-sequential-targets/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestSubsequence(self, arr: List[int], difference: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestSubsequence(vector<int>& arr, int difference) {
        
    }
};
```
