---
id: "526"
slug: "beautiful-arrangement"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming","backtracking","bitmask"]
ac_rate: 71.71115786033782
likes: 463
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/beautiful-arrangement/"
leetcode_com_url: "https://leetcode.com/problems/beautiful-arrangement/"
---

# 526. 优美的排列 / Beautiful Arrangement

## 中文题目

假设有从 1 到 n 的 n 个整数。用这些整数构造一个数组 `perm`（**下标从 1 开始**），只要满足下述条件 **之一** ，该数组就是一个 **优美的排列** ：

- `perm[i]` 能够被 `i` 整除
- `i` 能够被 `perm[i]` 整除

给你一个整数 `n` ，返回可以构造的 **优美排列** 的 **数量** 。

**示例 1：**

```
输入：n = 2
输出：2
解释：
第 1 个优美的排列是 [1,2]：
    - perm[1] = 1 能被 i = 1 整除
    - perm[2] = 2 能被 i = 2 整除
第 2 个优美的排列是 [2,1]:
    - perm[1] = 2 能被 i = 1 整除
    - i = 2 能被 perm[2] = 1 整除
```

**示例 2：**

```
输入：n = 1
输出：1
```

**提示：**

- `1 <= n <= 15`

## English Statement

Suppose you have `n` integers labeled `1` through `n`. A permutation of those `n` integers `perm` (**1-indexed**) is considered a **beautiful arrangement** if for every `i` (`1 <= i <= n`), **either** of the following is true:

- `perm[i]` is divisible by `i`.
- `i` is divisible by `perm[i]`.

Given an integer `n`, return *the **number** of the **beautiful arrangements** that you can construct*.

**Example 1:**

```
Input: n = 2
Output: 2
Explanation: 
The first beautiful arrangement is [1,2]:
    - perm[1] = 1 is divisible by i = 1
    - perm[2] = 2 is divisible by i = 2
The second beautiful arrangement is [2,1]:
    - perm[1] = 2 is divisible by i = 1
    - i = 2 is divisible by perm[2] = 1
```

**Example 2:**

```
Input: n = 1
Output: 1
```

**Constraints:**

- `1 <= n <= 15`

## Hints

_No hints available._

## Similar Questions

- [优美的排列 II](https://leetcode.cn/problems/beautiful-arrangement-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countArrangement(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countArrangement(int n) {
        
    }
};
```
