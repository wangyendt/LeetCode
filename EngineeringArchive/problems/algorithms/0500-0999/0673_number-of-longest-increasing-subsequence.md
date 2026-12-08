---
id: "673"
slug: "number-of-longest-increasing-subsequence"
difficulty: "Medium"
category: "Algorithms"
tags: ["binary-indexed-tree","segment-tree","array","dynamic-programming","longest-increasing-subsequence"]
ac_rate: 46.176349992515405
likes: 1009
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-longest-increasing-subsequence/"
leetcode_com_url: "https://leetcode.com/problems/number-of-longest-increasing-subsequence/"
---

# 673. 最长递增子序列的个数 / Number of Longest Increasing Subsequence

## 中文题目

给定一个未排序的整数数组 `nums` ， *返回最长递增子序列的个数* 。

**注意** 这个数列必须是 **严格** 递增的。

**示例 1:**

```
输入: [1,3,5,4,7]
输出: 2
解释: 有两个最长递增子序列，分别是 [1, 3, 4, 7] 和[1, 3, 5, 7]。
```

**示例 2:**

```
输入: [2,2,2,2,2]
输出: 5
解释: 最长递增子序列的长度是1，并且存在5个子序列的长度为1，因此输出5。
```

**提示:**

- `1 <= nums.length <= 2000`
- `-106 <= nums[i] <= 106`

## English Statement

Given an integer array `nums`, return *the number of longest increasing subsequences.*

**Notice** that the sequence has to be **strictly** increasing.

**Example 1:**

```
Input: nums = [1,3,5,4,7]
Output: 2
Explanation: The two longest increasing subsequences are [1, 3, 4, 7] and [1, 3, 5, 7].
```

**Example 2:**

```
Input: nums = [2,2,2,2,2]
Output: 5
Explanation: The length of the longest increasing subsequence is 1, and there are 5 increasing subsequences of length 1, so output 5.
```

**Constraints:**

- `1 <= nums.length <= 2000`
- `-106 <= nums[i] <= 106`
- The answer is guaranteed to fit inside a 32-bit integer.

## Hints

_No hints available._

## Similar Questions

- [最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/) (Medium)
- [最长连续递增序列](https://leetcode.cn/problems/longest-continuous-increasing-subsequence/) (Easy)
- [最长递增子序列 II](https://leetcode.cn/problems/longest-increasing-subsequence-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def findNumberOfLIS(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findNumberOfLIS(vector<int>& nums) {
        
    }
};
```
