---
id: "面试题 16.26"
slug: "calculator-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["stack","math","string"]
ac_rate: 40.96861484935611
likes: 120
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/calculator-lcci/"
leetcode_com_url: "https://leetcode.com/problems/calculator-lcci/"
---

# 面试题 16.26. 计算器 / Calculator LCCI

## 中文题目

给定一个包含正整数、加(+)、减(-)、乘(\*)、除(/)的算数表达式(括号除外)，计算其结果。

表达式仅包含非负整数，`+`， `-` ，`*`，`/` 四种运算符和空格  。 整数除法仅保留整数部分。

**示例 1：**

```
输入："3+2*2"
输出：7
```

**示例 2：**

```
输入：" 3/2 "
输出：1
```

**示例 3：**

```
输入：" 3+5 / 2 "
输出：5
```

**说明：**

- 你可以假设所给定的表达式都是有效的。
- 请**不要**使用内置的库函数 `eval`。

## English Statement

Given an arithmetic equation consisting of positive integers, +, -, \* and / (no paren­theses), compute the result.

The expression string contains only non-negative integers, +, -, \*, / operators and empty spaces . The integer division should truncate toward zero.

**Example 1:**

```
Input: "3+2*2"
Output: 7
```

**Example 2:**

```
Input: " 3/2 "
Output: 1
```

**Example 3:**

```
Input: " 3+5 / 2 "
Output: 5
```

**Note:**

- You may assume that the given expression is always valid.
- Do not use the eval built-in library function.

## Hints

- 我们可以从左到右处理表达式吗？为什么会失败？
- 乘法和除法是优先级较高的运算。在3\*4 + 5\*9/2 + 3这样的表达式中，乘法和除法部分需要组合在一起。
- 把它想成当你遇到乘法或除法时，跳至一个单独的“进程”来计算该结果。
- 你还可以维护两个栈，一个用于操作符，另一个用于数字。每次看到一个数字，就把它压入栈。那么操作符呢？什么时候从栈中取出操作符并将它们与数字进行计算？

## Similar Questions

_No similar questions listed._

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
