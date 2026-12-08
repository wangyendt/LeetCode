---
id: "446"
slug: "arithmetic-slices-ii-subsequence"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 53.7399212292297
likes: 353
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/arithmetic-slices-ii-subsequence/"
leetcode_com_url: "https://leetcode.com/problems/arithmetic-slices-ii-subsequence/"
---

# 446. 等差数列划分 II - 子序列 / Arithmetic Slices II - Subsequence

## 中文题目

给你一个整数数组 `nums` ，返回 `nums` 中所有 **等差子序列** 的数目。

如果一个序列中 **至少有三个元素** ，并且任意两个相邻元素之差相同，则称该序列为等差序列。

- 例如，`[1, 3, 5, 7, 9]`、`[7, 7, 7, 7]` 和 `[3, -1, -5, -9]` 都是等差序列。
- 再例如，`[1, 1, 2, 5, 7]` 不是等差序列。

数组中的子序列是从数组中删除一些元素（也可能不删除）得到的一个序列。

- 例如，`[2,5,10]` 是 `[1,2,1,2,4,1,5,10]` 的一个子序列。

题目数据保证答案是一个 **32-bit** 整数。

**示例 1：**

```
输入：nums = [2,4,6,8,10]
输出：7
解释：所有的等差子序列为：
[2,4,6]
[4,6,8]
[6,8,10]
[2,4,6,8]
[4,6,8,10]
[2,4,6,8,10]
[2,6,10]
```

**示例 2：**

```
输入：nums = [7,7,7,7,7]
输出：16
解释：数组中的任意子序列都是等差子序列。
```

**提示：**

- `1  <= nums.length <= 1000`
- `-231 <= nums[i] <= 231 - 1`

## English Statement

Given an integer array `nums`, return *the number of all the **arithmetic subsequences** of* `nums`.

A sequence of numbers is called arithmetic if it consists of **at least three elements** and if the difference between any two consecutive elements is the same.

- For example, `[1, 3, 5, 7, 9]`, `[7, 7, 7, 7]`, and `[3, -1, -5, -9]` are arithmetic sequences.
- For example, `[1, 1, 2, 5, 7]` is not an arithmetic sequence.

A **subsequence** of an array is a sequence that can be formed by removing some elements (possibly none) of the array.

- For example, `[2,5,10]` is a subsequence of `[1,2,1,2,4,1,5,10]`.

The test cases are generated so that the answer fits in **32-bit** integer.

**Example 1:**

```
Input: nums = [2,4,6,8,10]
Output: 7
Explanation: All arithmetic subsequence slices are:
[2,4,6]
[4,6,8]
[6,8,10]
[2,4,6,8]
[4,6,8,10]
[2,4,6,8,10]
[2,6,10]
```

**Example 2:**

```
Input: nums = [7,7,7,7,7]
Output: 16
Explanation: Any subsequence of this array is arithmetic.
```

**Constraints:**

- `1  <= nums.length <= 1000`
- `-231 <= nums[i] <= 231 - 1`

## Hints

_No hints available._

## Similar Questions

- [等差数列划分](https://leetcode.cn/problems/arithmetic-slices/) (Medium)
- [摧毁一系列目标](https://leetcode.cn/problems/destroy-sequential-targets/) (Medium)
- [统计回文子序列数目](https://leetcode.cn/problems/count-palindromic-subsequences/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numberOfArithmeticSlices(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfArithmeticSlices(vector<int>& nums) {
        
    }
};
```
