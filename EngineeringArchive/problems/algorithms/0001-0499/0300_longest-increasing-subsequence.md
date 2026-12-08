---
id: "300"
slug: "longest-increasing-subsequence"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","dynamic-programming","longest-increasing-subsequence"]
ac_rate: 59.216898413007804
likes: 4344
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-increasing-subsequence/"
leetcode_com_url: "https://leetcode.com/problems/longest-increasing-subsequence/"
---

# 300. 最长递增子序列 / Longest Increasing Subsequence

## 中文题目

给你一个整数数组 `nums` ，找到其中最长严格递增子序列的长度。

**子序列** 是由数组派生而来的序列，删除（或不删除）数组中的元素而不改变其余元素的顺序。例如，`[3,6,2,7]` 是数组 `[0,3,1,6,2,2,7]` 的子序列。

**示例 1：**

```
输入：nums = [10,9,2,5,3,7,101,18]
输出：4
解释：最长递增子序列是 [2,3,7,101]，因此长度为 4 。
```

**示例 2：**

```
输入：nums = [0,1,0,3,2,3]
输出：4
```

**示例 3：**

```
输入：nums = [7,7,7,7,7,7,7]
输出：1
```

**提示：**

- `1 <= nums.length <= 2500`
- `-104 <= nums[i] <= 104`

**进阶：**

- 你能将算法的时间复杂度降低到 `O(n log(n))` 吗?

## English Statement

Given an integer array `nums`, return *the length of the longest **strictly increasing*** ***subsequence***.

**Example 1:**

```
Input: nums = [10,9,2,5,3,7,101,18]
Output: 4
Explanation: The longest increasing subsequence is [2,3,7,101], therefore the length is 4.
```

**Example 2:**

```
Input: nums = [0,1,0,3,2,3]
Output: 4
```

**Example 3:**

```
Input: nums = [7,7,7,7,7,7,7]
Output: 1
```

**Constraints:**

- `1 <= nums.length <= 2500`
- `-104 <= nums[i] <= 104`

**Follow up:** Can you come up with an algorithm that runs in `O(n log(n))` time complexity?

## Hints

_No hints available._

## Similar Questions

- [递增的三元子序列](https://leetcode.cn/problems/increasing-triplet-subsequence/) (Medium)
- [俄罗斯套娃信封问题](https://leetcode.cn/problems/russian-doll-envelopes/) (Hard)
- [最长数对链](https://leetcode.cn/problems/maximum-length-of-pair-chain/) (Medium)
- [最长递增子序列的个数](https://leetcode.cn/problems/number-of-longest-increasing-subsequence/) (Medium)
- [两个字符串的最小ASCII删除和](https://leetcode.cn/problems/minimum-ascii-delete-sum-for-two-strings/) (Medium)
- [得到山形数组的最少删除次数](https://leetcode.cn/problems/minimum-number-of-removals-to-make-mountain-array/) (Hard)
- [找出到每个位置为止最长的有效障碍赛跑路线](https://leetcode.cn/problems/find-the-longest-valid-obstacle-course-at-each-position/) (Hard)
- [使数组 K 递增的最少操作次数](https://leetcode.cn/problems/minimum-operations-to-make-the-array-k-increasing/) (Hard)
- [最长理想子序列](https://leetcode.cn/problems/longest-ideal-subsequence/) (Medium)
- [你能拿走的最大图书数量](https://leetcode.cn/problems/maximum-number-of-books-you-can-take/) (Hard)
- [最长递增子序列 II](https://leetcode.cn/problems/longest-increasing-subsequence-ii/) (Hard)
- [求出最长好子序列 II](https://leetcode.cn/problems/find-the-maximum-length-of-a-good-subsequence-ii/) (Hard)
- [求出最长好子序列 I](https://leetcode.cn/problems/find-the-maximum-length-of-a-good-subsequence-i/) (Medium)
- [找出有效子序列的最大长度 I](https://leetcode.cn/problems/find-the-maximum-length-of-valid-subsequence-i/) (Medium)
- [找出有效子序列的最大长度 II](https://leetcode.cn/problems/find-the-maximum-length-of-valid-subsequence-ii/) (Medium)
- [最长相邻绝对差递减子序列](https://leetcode.cn/problems/longest-subsequence-with-decreasing-adjacent-difference/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int lengthOfLIS(vector<int>& nums) {
        
    }
};
```
