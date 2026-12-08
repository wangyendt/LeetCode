---
id: "2338"
slug: "count-the-number-of-ideal-arrays"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","dynamic-programming","combinatorics","number-theory","prime-factorization","fermats-little-theorem"]
ac_rate: 46.527038220328954
likes: 106
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-the-number-of-ideal-arrays/"
leetcode_com_url: "https://leetcode.com/problems/count-the-number-of-ideal-arrays/"
---

# 2338. 统计理想数组的数目 / Count the Number of Ideal Arrays

## 中文题目

给你两个整数 `n` 和 `maxValue` ，用于描述一个 **理想数组** 。

对于下标从 **0** 开始、长度为 `n` 的整数数组 `arr` ，如果满足以下条件，则认为该数组是一个 **理想数组** ：

- 每个 `arr[i]` 都是从 `1` 到 `maxValue` 范围内的一个值，其中 `0 <= i < n` 。
- 每个 `arr[i]` 都可以被 `arr[i - 1]` 整除，其中 `0 < i < n` 。

返回长度为 `n` 的 **不同** 理想数组的数目。由于答案可能很大，返回对 `109 + 7` 取余的结果。

**示例 1：**

```
输入：n = 2, maxValue = 5
输出：10
解释：存在以下理想数组：
- 以 1 开头的数组（5 个）：[1,1]、[1,2]、[1,3]、[1,4]、[1,5]
- 以 2 开头的数组（2 个）：[2,2]、[2,4]
- 以 3 开头的数组（1 个）：[3,3]
- 以 4 开头的数组（1 个）：[4,4]
- 以 5 开头的数组（1 个）：[5,5]
共计 5 + 2 + 1 + 1 + 1 = 10 个不同理想数组。
```

**示例 2：**

```
输入：n = 5, maxValue = 3
输出：11
解释：存在以下理想数组：
- 以 1 开头的数组（9 个）：
   - 不含其他不同值（1 个）：[1,1,1,1,1] 
   - 含一个不同值 2（4 个）：[1,1,1,1,2], [1,1,1,2,2], [1,1,2,2,2], [1,2,2,2,2]
   - 含一个不同值 3（4 个）：[1,1,1,1,3], [1,1,1,3,3], [1,1,3,3,3], [1,3,3,3,3]
- 以 2 开头的数组（1 个）：[2,2,2,2,2]
- 以 3 开头的数组（1 个）：[3,3,3,3,3]
共计 9 + 1 + 1 = 11 个不同理想数组。
```

**提示：**

- `2 <= n <= 104`
- `1 <= maxValue <= 104`

## English Statement

You are given two integers `n` and `maxValue`, which are used to describe an **ideal** array.

A **0-indexed** integer array `arr` of length `n` is considered **ideal** if the following conditions hold:

- Every `arr[i]` is a value from `1` to `maxValue`, for `0 <= i < n`.
- Every `arr[i]` is divisible by `arr[i - 1]`, for `0 < i < n`.

Return *the number of **distinct** ideal arrays of length* `n`. Since the answer may be very large, return it modulo `109 + 7`.

**Example 1:**

```
Input: n = 2, maxValue = 5
Output: 10
Explanation: The following are the possible ideal arrays:
- Arrays starting with the value 1 (5 arrays): [1,1], [1,2], [1,3], [1,4], [1,5]
- Arrays starting with the value 2 (2 arrays): [2,2], [2,4]
- Arrays starting with the value 3 (1 array): [3,3]
- Arrays starting with the value 4 (1 array): [4,4]
- Arrays starting with the value 5 (1 array): [5,5]
There are a total of 5 + 2 + 1 + 1 + 1 = 10 distinct ideal arrays.
```

**Example 2:**

```
Input: n = 5, maxValue = 3
Output: 11
Explanation: The following are the possible ideal arrays:
- Arrays starting with the value 1 (9 arrays): 
   - With no other distinct values (1 array): [1,1,1,1,1] 
   - With 2nd distinct value 2 (4 arrays): [1,1,1,1,2], [1,1,1,2,2], [1,1,2,2,2], [1,2,2,2,2]
   - With 2nd distinct value 3 (4 arrays): [1,1,1,1,3], [1,1,1,3,3], [1,1,3,3,3], [1,3,3,3,3]
- Arrays starting with the value 2 (1 array): [2,2,2,2,2]
- Arrays starting with the value 3 (1 array): [3,3,3,3,3]
There are a total of 9 + 1 + 1 = 11 distinct ideal arrays.
```

**Constraints:**

- `2 <= n <= 104`
- `1 <= maxValue <= 104`

## Hints

- Notice that an ideal array is non-decreasing.
- Consider an alternative problem: where an ideal array must also be strictly increasing. Can you use DP to solve it?
- Will combinatorics help to get an answer from the alternative problem to the actual problem?

## Similar Questions

- [生成乘积数组的方案数](https://leetcode.cn/problems/count-ways-to-make-array-with-product/) (Hard)
- [统计美丽子数组数目](https://leetcode.cn/problems/count-the-number-of-beautiful-subarrays/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def idealArrays(self, n: int, maxValue: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int idealArrays(int n, int maxValue) {
        
    }
};
```
