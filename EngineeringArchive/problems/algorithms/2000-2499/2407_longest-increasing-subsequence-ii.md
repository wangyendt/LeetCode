---
id: "2407"
slug: "longest-increasing-subsequence-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["binary-indexed-tree","segment-tree","queue","array","divide-and-conquer","dynamic-programming","monotonic-queue"]
ac_rate: 33.70476317189995
likes: 107
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-increasing-subsequence-ii/"
leetcode_com_url: "https://leetcode.com/problems/longest-increasing-subsequence-ii/"
---

# 2407. 最长递增子序列 II / Longest Increasing Subsequence II

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` 。

找到 `nums` 中满足以下要求的最长子序列：

- 子序列 **严格递增**
- 子序列中相邻元素的差值 **不超过** `k` 。

请你返回满足上述要求的 **最长子序列** 的长度。

**子序列** 是从一个数组中删除部分元素后，剩余元素不改变顺序得到的数组。

**示例 1：**

```
输入：nums = [4,2,1,4,3,4,5,8,15], k = 3
输出：5
解释：
满足要求的最长子序列是 [1,3,4,5,8] 。
子序列长度为 5 ，所以我们返回 5 。
注意子序列 [1,3,4,5,8,15] 不满足要求，因为 15 - 8 = 7 大于 3 。
```

**示例 2：**

```
输入：nums = [7,4,5,1,8,12,4,7], k = 5
输出：4
解释：
满足要求的最长子序列是 [4,5,8,12] 。
子序列长度为 4 ，所以我们返回 4 。
```

**示例 3：**

```
输入：nums = [1,5], k = 1
输出：1
解释：
满足要求的最长子序列是 [1] 。
子序列长度为 1 ，所以我们返回 1 。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i], k <= 105`

## English Statement

You are given an integer array `nums` and an integer `k`.

Find the longest subsequence of `nums` that meets the following requirements:

- The subsequence is **strictly increasing** and
- The difference between adjacent elements in the subsequence is **at most** `k`.

Return *the length of the **longest** **subsequence** that meets the requirements.*

A **subsequence** is an array that can be derived from another array by deleting some or no elements without changing the order of the remaining elements.

**Example 1:**

```
Input: nums = [4,2,1,4,3,4,5,8,15], k = 3
Output: 5
Explanation:
The longest subsequence that meets the requirements is [1,3,4,5,8].
The subsequence has a length of 5, so we return 5.
Note that the subsequence [1,3,4,5,8,15] does not meet the requirements because 15 - 8 = 7 is larger than 3.
```

**Example 2:**

```
Input: nums = [7,4,5,1,8,12,4,7], k = 5
Output: 4
Explanation:
The longest subsequence that meets the requirements is [4,5,8,12].
The subsequence has a length of 4, so we return 4.
```

**Example 3:**

```
Input: nums = [1,5], k = 1
Output: 1
Explanation:
The longest subsequence that meets the requirements is [1].
The subsequence has a length of 1, so we return 1.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i], k <= 105`

## Hints

- We can use dynamic programming. Let dp\[i\]\[val\] be the answer using only the first i + 1 elements, and the last element in the subsequence is equal to val.
- The only value that might change between dp\[i - 1\] and dp\[i\] are dp\[i - 1\]\[val\] and dp\[i\]\[val\].
- Try using dp\[i - 1\] and the fact that the second last element in the subsequence has to fall within a range to calculate dp\[i\]\[val\].
- We can use a segment tree to find the maximum value in dp\[i - 1\] within a certain range.

## Similar Questions

- [最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/) (Medium)
- [最长递增子序列的个数](https://leetcode.cn/problems/number-of-longest-increasing-subsequence/) (Medium)
- [最长连续递增序列](https://leetcode.cn/problems/longest-continuous-increasing-subsequence/) (Easy)
- [由单个字符重复的最长子字符串](https://leetcode.cn/problems/longest-substring-of-one-repeating-character/) (Hard)
- [以组为单位订音乐会的门票](https://leetcode.cn/problems/booking-concert-tickets-in-groups/) (Hard)
- [最长相邻绝对差递减子序列](https://leetcode.cn/problems/longest-subsequence-with-decreasing-adjacent-difference/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def lengthOfLIS(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int lengthOfLIS(vector<int>& nums, int k) {
        
    }
};
```
