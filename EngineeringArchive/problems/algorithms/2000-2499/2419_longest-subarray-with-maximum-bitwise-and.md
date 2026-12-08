---
id: "2419"
slug: "longest-subarray-with-maximum-bitwise-and"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","brainteaser","array"]
ac_rate: 51.59179413063551
likes: 52
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/longest-subarray-with-maximum-bitwise-and/"
leetcode_com_url: "https://leetcode.com/problems/longest-subarray-with-maximum-bitwise-and/"
---

# 2419. 按位与最大的最长子数组 / Longest Subarray With Maximum Bitwise AND

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 。

考虑 `nums` 中进行 **按位与（bitwise AND）**运算得到的值 **最大** 的 **非空** 子数组。

- 换句话说，令 `k` 是 `nums` **任意** 子数组执行按位与运算所能得到的最大值。那么，只需要考虑那些执行一次按位与运算后等于 `k` 的子数组。

返回满足要求的 **最长** 子数组的长度。

数组的按位与就是对数组中的所有数字进行按位与运算。

**子数组** 是数组中的一个连续元素序列。

**示例 1：**

```
输入：nums = [1,2,3,3,2,2]
输出：2
解释：
子数组按位与运算的最大值是 3 。
能得到此结果的最长子数组是 [3,3]，所以返回 2 。
```

**示例 2：**

```
输入：nums = [1,2,3,4]
输出：1
解释：
子数组按位与运算的最大值是 4 。 
能得到此结果的最长子数组是 [4]，所以返回 1 。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## English Statement

You are given an integer array `nums` of size `n`.

Consider a **non-empty** subarray from `nums` that has the **maximum** possible **bitwise AND**.

- In other words, let `k` be the maximum value of the bitwise AND of **any** subarray of `nums`. Then, only subarrays with a bitwise AND equal to `k` should be considered.

Return *the length of the **longest** such subarray*.

The bitwise AND of an array is the bitwise AND of all the numbers in it.

A **subarray** is a contiguous sequence of elements within an array.

**Example 1:**

```
Input: nums = [1,2,3,3,2,2]
Output: 2
Explanation:
The maximum possible bitwise AND of a subarray is 3.
The longest subarray with that value is [3,3], so we return 2.
```

**Example 2:**

```
Input: nums = [1,2,3,4]
Output: 1
Explanation:
The maximum possible bitwise AND of a subarray is 4.
The longest subarray with that value is [4], so we return 1.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## Hints

- Notice that the bitwise AND of two different numbers will always be strictly less than the maximum of those two numbers.
- What does that tell us about the nature of the subarray that we should choose?

## Similar Questions

- [字符串中不同整数的数目](https://leetcode.cn/problems/number-of-different-integers-in-a-string/) (Easy)
- [如果相邻两个颜色均相同则删除当前颜色](https://leetcode.cn/problems/remove-colored-pieces-if-both-neighbors-are-the-same-color/) (Medium)
- [统计按位或能得到最大值的子集数目](https://leetcode.cn/problems/count-number-of-maximum-bitwise-or-subsets/) (Medium)
- [按位或最大的最小子数组长度](https://leetcode.cn/problems/smallest-subarrays-with-maximum-bitwise-or/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        
    }
};
```
