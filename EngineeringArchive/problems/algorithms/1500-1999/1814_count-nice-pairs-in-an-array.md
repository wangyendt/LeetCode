---
id: "1814"
slug: "count-nice-pairs-in-an-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","math","counting"]
ac_rate: 50.373974192285644
likes: 144
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-nice-pairs-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/count-nice-pairs-in-an-array/"
---

# 1814. 统计一个数组中好对子的数目 / Count Nice Pairs in an Array

## 中文题目

给你一个数组 `nums` ，数组中只包含非负整数。定义 `rev(x)` 的值为将整数 `x` 各个数字位反转得到的结果。比方说 `rev(123) = 321` ， `rev(120) = 21` 。我们称满足下面条件的下标对 `(i, j)` 是 **好的** ：

- `0 <= i < j < nums.length`
- `nums[i] + rev(nums[j]) == nums[j] + rev(nums[i])`

请你返回好下标对的数目。由于结果可能会很大，请将结果对 `109 + 7` **取余** 后返回。

**示例 1：**

```
输入：nums = [42,11,1,97]
输出：2
解释：两个坐标对为：
 - (0,3)：42 + rev(97) = 42 + 79 = 121, 97 + rev(42) = 97 + 24 = 121 。
 - (1,2)：11 + rev(1) = 11 + 1 = 12, 1 + rev(11) = 1 + 11 = 12 。
```

**示例 2：**

```
输入：nums = [13,10,35,24,76]
输出：4
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## English Statement

You are given an array `nums` that consists of non-negative integers. Let us define `rev(x)` as the reverse of the non-negative integer `x`. For example, `rev(123) = 321`, and `rev(120) = 21`. A pair of indices `(i, j)` is **nice** if it satisfies all of the following conditions:

- `0 <= i < j < nums.length`
- `nums[i] + rev(nums[j]) == nums[j] + rev(nums[i])`

Return *the number of nice pairs of indices*. Since that number can be too large, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: nums = [42,11,1,97]
Output: 2
Explanation: The two pairs are:
 - (0,3) : 42 + rev(97) = 42 + 79 = 121, 97 + rev(42) = 97 + 24 = 121.
 - (1,2) : 11 + rev(1) = 11 + 1 = 12, 1 + rev(11) = 1 + 11 = 12.
```

**Example 2:**

```
Input: nums = [13,10,35,24,76]
Output: 4
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## Hints

- The condition can be rearranged to (nums\[i\] - rev(nums\[i\])) == (nums\[j\] - rev(nums\[j\])).
- Transform each nums\[i\] into (nums\[i\] - rev(nums\[i\])). Then, count the number of (i, j) pairs that have equal values.
- Keep a map storing the frequencies of values that you have seen so far. For each i, check if nums\[i\] is in the map. If it is, then add that count to the overall count. Then, increment the frequency of nums\[i\].

## Similar Questions

- [可互换矩形的组数](https://leetcode.cn/problems/number-of-pairs-of-interchangeable-rectangles/) (Medium)
- [统计坏数对的数目](https://leetcode.cn/problems/count-number-of-bad-pairs/) (Medium)
- [满足不等式的数对数目](https://leetcode.cn/problems/number-of-pairs-satisfying-inequality/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countNicePairs(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countNicePairs(vector<int>& nums) {
        
    }
};
```
