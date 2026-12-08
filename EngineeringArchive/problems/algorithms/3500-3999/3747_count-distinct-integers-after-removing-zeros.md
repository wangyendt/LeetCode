---
id: "3747"
slug: "count-distinct-integers-after-removing-zeros"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","dynamic-programming"]
ac_rate: 34.959957287773626
likes: 15
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-distinct-integers-after-removing-zeros/"
leetcode_com_url: "https://leetcode.com/problems/count-distinct-integers-after-removing-zeros/"
---

# 3747. 统计移除零后不同整数的数目 / Count Distinct Integers After Removing Zeros

## 中文题目

给你一个 **正** 整数 `n`。

对于从 1 到 `n` 的每个整数 `x`，我们记下通过移除 `x` 的十进制表示中的所有零而得到的整数。

返回一个整数，表示记下的 **不同** 整数的数量。

**示例 1：**

**输入：**n = 10

**输出：**9

**解释：**

我们记下的整数是 1, 2, 3, 4, 5, 6, 7, 8, 9, 1。有 9 个不同的整数 (1, 2, 3, 4, 5, 6, 7, 8, 9)。

**示例 2：**

**输入：**n = 3

**输出：**3

**解释：**

我们记下的整数是 1, 2, 3。有 3 个不同的整数 (1, 2, 3)。

**提示：**

- `1 <= n <= 1015`

## English Statement

You are given a **positive** integer `n`.

For every integer `x` from 1 to `n`, we write down the integer obtained by removing all zeros from the decimal representation of `x`.

Return an integer denoting the number of **distinct** integers written down.

**Example 1:**

**Input:** n = 10

**Output:** 9

**Explanation:**

The integers we wrote down are 1, 2, 3, 4, 5, 6, 7, 8, 9, 1. There are 9 distinct integers (1, 2, 3, 4, 5, 6, 7, 8, 9).

**Example 2:**

**Input:** n = 3

**Output:** 3

**Explanation:**

The integers we wrote down are 1, 2, 3. There are 3 distinct integers (1, 2, 3).

**Constraints:**

- `1 <= n <= 1015`

## Hints

- Build integers less than or equal to `n` using only digits from 1 to 9
- Count such integers using math or digit DP

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countDistinct(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countDistinct(long long n) {
        
    }
};
```
