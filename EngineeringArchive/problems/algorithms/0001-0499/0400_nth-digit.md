---
id: "400"
slug: "nth-digit"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","binary-search"]
ac_rate: 45.89338962445034
likes: 449
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/nth-digit/"
leetcode_com_url: "https://leetcode.com/problems/nth-digit/"
---

# 400. 第 N 位数字 / Nth Digit

## 中文题目

给你一个整数 `n` ，请你在无限的整数序列 `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, ...]` 中找出并返回第 `n` 位上的数字。

**示例 1：**

```
输入：n = 3
输出：3
```

**示例 2：**

```
输入：n = 11
输出：0
解释：第 11 位数字在序列 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, ... 里是 0 ，它是 10 的一部分。
```

**提示：**

- `1 <= n <= 231 - 1`

## English Statement

Given an integer `n`, return the `nth` digit of the infinite integer sequence `[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, ...]`.

**Example 1:**

```
Input: n = 3
Output: 3
```

**Example 2:**

```
Input: n = 11
Output: 0
Explanation: The 11th digit of the sequence 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, ... is a 0, which is part of the number 10.
```

**Constraints:**

- `1 <= n <= 231 - 1`

## Hints

_No hints available._

## Similar Questions

- [无限字符串里第 K 个数字](https://leetcode.cn/problems/k-th-digit-in-infinite-string/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findNthDigit(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findNthDigit(int n) {
        
    }
};
```
