---
id: "1012"
slug: "numbers-with-repeated-digits"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","dynamic-programming"]
ac_rate: 55.49772003785598
likes: 292
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/numbers-with-repeated-digits/"
leetcode_com_url: "https://leetcode.com/problems/numbers-with-repeated-digits/"
---

# 1012. 至少有 1 位重复的数字 / Numbers With Repeated Digits

## 中文题目

给定正整数 `n`，返回在 `[1, n]` 范围内具有 **至少 1 位** 重复数字的正整数的个数。

**示例 1：**

```
输入：n = 20
输出：1
解释：具有至少 1 位重复数字的正数（<= 20）只有 11 。
```

**示例 2：**

```
输入：n = 100
输出：10
解释：具有至少 1 位重复数字的正数（<= 100）有 11，22，33，44，55，66，77，88，99 和 100 。
```

**示例 3：**

```
输入：n = 1000
输出：262
```

**提示：**

- `1 <= n <= 109`

## English Statement

Given an integer `n`, return *the number of positive integers in the range* `[1, n]` *that have **at least one** repeated digit*.

**Example 1:**

```
Input: n = 20
Output: 1
Explanation: The only positive number (<= 20) with at least 1 repeated digit is 11.
```

**Example 2:**

```
Input: n = 100
Output: 10
Explanation: The positive numbers (<= 100) with atleast 1 repeated digit are 11, 22, 33, 44, 55, 66, 77, 88, 99, and 100.
```

**Example 3:**

```
Input: n = 1000
Output: 262
```

**Constraints:**

- `1 <= n <= 109`

## Hints

- How many numbers with no duplicate digits? How many numbers with K digits and no duplicates?
- How many numbers with same length as N? How many numbers with same prefix as N?

## Similar Questions

- [统计强大整数的数目](https://leetcode.cn/problems/count-the-number-of-powerful-integers/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numDupDigitsAtMostN(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numDupDigitsAtMostN(int n) {
        
    }
};
```
