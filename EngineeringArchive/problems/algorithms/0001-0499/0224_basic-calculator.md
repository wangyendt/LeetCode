---
id: "224"
slug: "basic-calculator"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","recursion","math","string"]
ac_rate: 43.8697160090475
likes: 1223
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/basic-calculator/"
leetcode_com_url: "https://leetcode.com/problems/basic-calculator/"
---

# 224. 基本计算器 / Basic Calculator

## 中文题目

给你一个字符串表达式 `s` ，请你实现一个基本计算器来计算并返回它的值。

注意:不允许使用任何将字符串作为数学表达式计算的内置函数，比如 `eval()` 。

**示例 1：**

```
输入：s = "1 + 1"
输出：2
```

**示例 2：**

```
输入：s = " 2-1 + 2 "
输出：3
```

**示例 3：**

```
输入：s = "(1+(4+5+2)-3)+(6+8)"
输出：23
```

**提示：**

- `1 <= s.length <= 3 * 105`
- `s` 由数字、`'+'`、`'-'`、`'('`、`')'`、和 `' '` 组成
- `s` 表示一个有效的表达式
- `'+'` 不能用作一元运算(例如， `"+1"` 和 `"+(2 + 3)"` 无效)
- `'-'` 可以用作一元运算(即 `"-1"` 和 `"-(2 + 3)"` 是有效的)
- 输入中不存在两个连续的操作符
- 每个数字和运行的计算将适合于一个有符号的 32位 整数

## English Statement

Given a string `s` representing a valid expression, implement a basic calculator to evaluate it, and return *the result of the evaluation*.

**Note:** You are **not** allowed to use any built-in function which evaluates strings as mathematical expressions, such as `eval()`.

**Example 1:**

```
Input: s = "1 + 1"
Output: 2
```

**Example 2:**

```
Input: s = " 2-1 + 2 "
Output: 3
```

**Example 3:**

```
Input: s = "(1+(4+5+2)-3)+(6+8)"
Output: 23
```

**Constraints:**

- `1 <= s.length <= 3 * 105`
- `s` consists of digits, `'+'`, `'-'`, `'('`, `')'`, and `' '`.
- `s` represents a valid expression.
- `'+'` is **not** used as a unary operation (i.e., `"+1"` and `"+(2 + 3)"` is invalid).
- `'-'` could be used as a unary operation (i.e., `"-1"` and `"-(2 + 3)"` is valid).
- There will be no two consecutive operators in the input.
- Every number and running calculation will fit in a signed 32-bit integer.

## Hints

_No hints available._

## Similar Questions

- [逆波兰表达式求值](https://leetcode.cn/problems/evaluate-reverse-polish-notation/) (Medium)
- [基本计算器 II](https://leetcode.cn/problems/basic-calculator-ii/) (Medium)
- [为运算表达式设计优先级](https://leetcode.cn/problems/different-ways-to-add-parentheses/) (Medium)
- [给表达式添加运算符](https://leetcode.cn/problems/expression-add-operators/) (Hard)
- [基本计算器 III](https://leetcode.cn/problems/basic-calculator-iii/) (Hard)
- [解出数学表达式的学生分数](https://leetcode.cn/problems/the-score-of-students-solving-math-expression/) (Hard)
- [向表达式添加括号后的最小结果](https://leetcode.cn/problems/minimize-result-by-adding-parentheses-to-expression/) (Medium)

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
