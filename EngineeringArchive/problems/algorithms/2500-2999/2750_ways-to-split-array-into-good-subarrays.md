---
id: "2750"
slug: "ways-to-split-array-into-good-subarrays"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","dynamic-programming"]
ac_rate: 42.44539806571447
likes: 18
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/ways-to-split-array-into-good-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/ways-to-split-array-into-good-subarrays/"
---

# 2750. 将数组划分成若干好子数组的方式 / Ways to Split Array Into Good Subarrays

## 中文题目

给你一个二元数组 `nums` 。

如果数组中的某个子数组 **恰好** 只存在 **一** 个值为 `1` 的元素，则认为该子数组是一个 **好子数组** 。

请你统计将数组 `nums` 划分成若干 **好子数组** 的方法数，并以整数形式返回。由于数字可能很大，返回其对 `109 + 7` **取余** 之后的结果。

子数组是数组中的一个连续 **非空** 元素序列。

**示例 1：**

```
输入：nums = [0,1,0,0,1]
输出：3
解释：存在 3 种可以将 nums 划分成若干好子数组的方式：
- [0,1] [0,0,1]
- [0,1,0] [0,1]
- [0,1,0,0] [1]
```

**示例 2：**

```
输入：nums = [0,1,0]
输出：1
解释：存在 1 种可以将 nums 划分成若干好子数组的方式：
- [0,1,0]
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 1`

## English Statement

You are given a binary array `nums`.

A subarray of an array is **good** if it contains **exactly** **one** element with the value `1`.

Return *an integer denoting the number of ways to split the array* `nums` *into **good** subarrays*. As the number may be too large, return it **modulo** `109 + 7`.

A subarray is a contiguous **non-empty** sequence of elements within an array.

**Example 1:**

```
Input: nums = [0,1,0,0,1]
Output: 3
Explanation: There are 3 ways to split nums into good subarrays:
- [0,1] [0,0,1]
- [0,1,0] [0,1]
- [0,1,0,0] [1]
```

**Example 2:**

```
Input: nums = [0,1,0]
Output: 1
Explanation: There is 1 way to split nums into good subarrays:
- [0,1,0]
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 1`

## Hints

- If the array consists of only 0s answer is 0.
- In the final split, exactly one separation point exists between two consecutive 1s.
- In how many ways can separation points be put?

## Similar Questions

- [和相同的二元子数组](https://leetcode.cn/problems/binary-subarrays-with-sum/) (Medium)
- [统计「优美子数组」](https://leetcode.cn/problems/count-number-of-nice-subarrays/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numberOfGoodSubarraySplits(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfGoodSubarraySplits(vector<int>& nums) {
        
    }
};
```
