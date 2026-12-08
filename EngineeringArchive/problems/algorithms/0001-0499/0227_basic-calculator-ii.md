---
id: "227"
slug: "basic-calculator-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","math","string"]
ac_rate: 46.54984247705366
likes: 902
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/basic-calculator-ii/"
leetcode_com_url: "https://leetcode.com/problems/basic-calculator-ii/"
---

# 227. 基本计算器 II / Basic Calculator II

## 中文题目

给你一个字符串表达式 `s` ，请你实现一个基本计算器来计算并返回它的值。

整数除法仅保留整数部分。

你可以假设给定的表达式总是有效的。所有中间结果将在 `[-231, 231 - 1]` 的范围内。

**注意：**不允许使用任何将字符串作为数学表达式计算的内置函数，比如 `eval()` 。

**示例 1：**

```
输入：s = "3+2*2"
输出：7
```

**示例 2：**

```
输入：s = " 3/2 "
输出：1
```

**示例 3：**

```
输入：s = " 3+5 / 2 "
输出：5
```

**提示：**

- `1 <= s.length <= 3 * 105`
- `s` 由整数和算符 `('+', '-', '*', '/')` 组成，中间由一些空格隔开
- `s` 表示一个有效表达式
- 表达式中的所有整数都是非负整数，且在范围 `[0, 231 - 1]` 内
- 题目数据 **保证** 答案是一个 **32-bit 整数**

## English Statement

Given a string `s` which represents an expression, *evaluate this expression and return its value*.

The integer division should truncate toward zero.

You may assume that the given expression is always valid. All intermediate results will be in the range of `[-231, 231 - 1]`.

**Note:** You are not allowed to use any built-in function which evaluates strings as mathematical expressions, such as `eval()`.

**Example 1:**

```
Input: s = "3+2*2"
Output: 7
```

**Example 2:**

```
Input: s = " 3/2 "
Output: 1
```

**Example 3:**

```
Input: s = " 3+5 / 2 "
Output: 5
```

**Constraints:**

- `1 <= s.length <= 3 * 105`
- `s` consists of integers and operators `('+', '-', '*', '/')` separated by some number of spaces.
- `s` represents a valid expression.
- All the integers in the expression are non-negative integers in the range `[0, 231 - 1]`.
- The answer is **guaranteed** to fit in a **32-bit integer**.

## Hints

_No hints available._

## Similar Questions

- [基本计算器](https://leetcode.cn/problems/basic-calculator/) (Hard)
- [给表达式添加运算符](https://leetcode.cn/problems/expression-add-operators/) (Hard)
- [基本计算器 III](https://leetcode.cn/problems/basic-calculator-iii/) (Hard)
- [计算有效表达式](https://leetcode.cn/problems/evaluate-valid-expressions/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def calculate(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int calculate(string s) {
        
    }
};
```
