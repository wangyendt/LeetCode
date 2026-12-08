---
id: "166"
slug: "fraction-to-recurring-decimal"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","math","string"]
ac_rate: 34.74853563386819
likes: 562
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/fraction-to-recurring-decimal/"
leetcode_com_url: "https://leetcode.com/problems/fraction-to-recurring-decimal/"
---

# 166. 分数到小数 / Fraction to Recurring Decimal

## 中文题目

给定两个整数，分别表示分数的分子 `numerator` 和分母 `denominator`，以 **字符串形式返回小数** 。

如果小数部分为循环小数，则将循环的部分括在括号内。

如果存在多个答案，只需返回 **任意一个** 。

对于所有给定的输入，**保证** 答案字符串的长度小于 `104` 。

**注意**，如果分数可以表示为有限长度的字符串，则 **必须** 返回它。

**示例 1：**

```
输入：numerator = 1, denominator = 2
输出："0.5"
```

**示例 2：**

```
输入：numerator = 2, denominator = 1
输出："2"
```

**示例 3：**

```
输入：numerator = 4, denominator = 333
输出："0.(012)"
```

**提示：**

- `-231 <= numerator, denominator <= 231 - 1`
- `denominator != 0`

## English Statement

Given two integers representing the `numerator` and `denominator` of a fraction, return *the fraction in string format*.

If the fractional part is repeating, enclose the repeating part in parentheses

If multiple answers are possible, return **any of them**.

It is **guaranteed** that the length of the answer string is less than `104` for all the given inputs.

**Note** that if the fraction can be represented as a *finite length string*, you **must** return it.

**Example 1:**

```
Input: numerator = 1, denominator = 2
Output: "0.5"
```

**Example 2:**

```
Input: numerator = 2, denominator = 1
Output: "2"
```

**Example 3:**

```
Input: numerator = 4, denominator = 333
Output: "0.(012)"
```

**Constraints:**

- `-231 <= numerator, denominator <= 231 - 1`
- `denominator != 0`

## Hints

- No scary math, just apply elementary math knowledge. Still remember how to perform a *long division*?
- Try a long division on 4/9, the repeating part is obvious. Now try 4/333. Do you see a pattern?
- Notice that once the remainder starts repeating, so does the divided result.
- Be wary of edge cases! List out as many test cases as you can think of and test your code thoroughly.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string fractionToDecimal(int numerator, int denominator) {
        
    }
};
```
