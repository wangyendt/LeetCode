---
id: "2401"
slug: "longest-nice-subarray"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","sliding-window"]
ac_rate: 58.36480721680298
likes: 103
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-nice-subarray/"
leetcode_com_url: "https://leetcode.com/problems/longest-nice-subarray/"
---

# 2401. 最长优雅子数组 / Longest Nice Subarray

## 中文题目

给你一个由 **正** 整数组成的数组 `nums` 。

如果 `nums` 的子数组中位于 **不同** 位置的每对元素按位 **与（AND）**运算的结果等于 `0` ，则称该子数组为 **优雅** 子数组。

返回 **最长** 的优雅子数组的长度。

**子数组** 是数组中的一个 **连续** 部分。

**注意：**长度为 `1` 的子数组始终视作优雅子数组。

**示例 1：**

```
输入：nums = [1,3,8,48,10]
输出：3
解释：最长的优雅子数组是 [3,8,48] 。子数组满足题目条件：
- 3 AND 8 = 0
- 3 AND 48 = 0
- 8 AND 48 = 0
可以证明不存在更长的优雅子数组，所以返回 3 。
```

**示例 2：**

```
输入：nums = [3,1,5,11,13]
输出：1
解释：最长的优雅子数组长度为 1 ，任何长度为 1 的子数组都满足题目条件。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an array `nums` consisting of **positive** integers.

We call a subarray of `nums` **nice** if the bitwise **AND** of every pair of elements that are in **different** positions in the subarray is equal to `0`.

Return *the length of the **longest** nice subarray*.

A **subarray** is a **contiguous** part of an array.

**Note** that subarrays of length `1` are always considered nice.

**Example 1:**

```
Input: nums = [1,3,8,48,10]
Output: 3
Explanation: The longest nice subarray is [3,8,48]. This subarray satisfies the conditions:
- 3 AND 8 = 0.
- 3 AND 48 = 0.
- 8 AND 48 = 0.
It can be proven that no longer nice subarray can be obtained, so we return 3.
```

**Example 2:**

```
Input: nums = [3,1,5,11,13]
Output: 1
Explanation: The length of the longest nice subarray is 1. Any subarray of length 1 can be chosen.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- What is the maximum possible length of a nice subarray?
- If two numbers have bitwise AND equal to zero, they do not have any common set bit. A number `x <= 109` only has 30 bits, hence the length of the longest nice subarray cannot exceed 30.

## Similar Questions

- [无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) (Medium)
- [数字范围按位与](https://leetcode.cn/problems/bitwise-and-of-numbers-range/) (Medium)
- [子数组按位或操作](https://leetcode.cn/problems/bitwise-ors-of-subarrays/) (Medium)
- [水果成篮](https://leetcode.cn/problems/fruit-into-baskets/) (Medium)
- [最大连续1的个数 III](https://leetcode.cn/problems/max-consecutive-ones-iii/) (Medium)
- [尽可能使字符串相等](https://leetcode.cn/problems/get-equal-substrings-within-budget/) (Medium)
- [最高频元素的频数](https://leetcode.cn/problems/frequency-of-the-most-frequent-element/) (Medium)
- [所有元音按顺序排布的最长子字符串](https://leetcode.cn/problems/longest-substring-of-all-vowels-in-order/) (Medium)
- [考试的最大困扰度](https://leetcode.cn/problems/maximize-the-confusion-of-an-exam/) (Medium)
- [长度为 K 子数组中的最大和](https://leetcode.cn/problems/maximum-sum-of-distinct-subarrays-with-length-k/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestNiceSubarray(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestNiceSubarray(vector<int>& nums) {
        
    }
};
```
