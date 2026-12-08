---
id: "1925"
slug: "count-square-sum-triples"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","enumeration"]
ac_rate: 71.5300535325368
likes: 46
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-square-sum-triples/"
leetcode_com_url: "https://leetcode.com/problems/count-square-sum-triples/"
---

# 1925. 统计平方和三元组的数目 / Count Square Sum Triples

## 中文题目

一个 **平方和三元组** `(a,b,c)` 指的是满足 `a2 + b2 = c2` 的 **整数** 三元组 `a`，`b` 和 `c` 。

给你一个整数 `n` ，请你返回满足 `1 <= a, b, c <= n` 的 **平方和三元组** 的数目。

**示例 1：**

```
输入：n = 5
输出：2
解释：平方和三元组为 (3,4,5) 和 (4,3,5) 。
```

**示例 2：**

```
输入：n = 10
输出：4
解释：平方和三元组为 (3,4,5)，(4,3,5)，(6,8,10) 和 (8,6,10) 。
```

**提示：**

- `1 <= n <= 250`

## English Statement

A **square triple** `(a,b,c)` is a triple where `a`, `b`, and `c` are **integers** and `a2 + b2 = c2`.

Given an integer `n`, return *the number of **square triples** such that* `1 <= a, b, c <= n`.

**Example 1:**

```
Input: n = 5
Output: 2
Explanation: The square triples are (3,4,5) and (4,3,5).
```

**Example 2:**

```
Input: n = 10
Output: 4
Explanation: The square triples are (3,4,5), (4,3,5), (6,8,10), and (8,6,10).
```

**Constraints:**

- `1 <= n <= 250`

## Hints

- Iterate over all possible pairs (a,b) and check that the square root of a \* a + b \* b is an integers less than or equal n
- You can check that the square root of an integer is an integer using binary seach or a builtin function like sqrt

## Similar Questions

- [数组中不等三元组的数目](https://leetcode.cn/problems/number-of-unequal-triplets-in-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countTriples(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countTriples(int n) {
        
    }
};
```
