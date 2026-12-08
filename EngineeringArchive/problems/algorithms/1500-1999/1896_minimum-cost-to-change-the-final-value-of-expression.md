---
id: "1896"
slug: "minimum-cost-to-change-the-final-value-of-expression"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","math","string","dynamic-programming"]
ac_rate: 51.596483109671446
likes: 35
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-change-the-final-value-of-expression/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-change-the-final-value-of-expression/"
---

# 1896. 反转表达式值的最少操作次数 / Minimum Cost to Change the Final Value of Expression

## 中文题目

给你一个 **有效的** 布尔表达式，用字符串 `expression` 表示。这个字符串包含字符 `'1'`，`'0'`，`'&'`（按位 **与** 运算），`'|'`（按位 **或** 运算），`'('` 和 `')'` 。

- 比方说，`"()1|1"` 和 `"(1)&()"` **不是有效** 布尔表达式。而 `"1"`， `"(((1))|(0))"` 和 `"1|(0&(1))"` 是 **有效** 布尔表达式。

你的目标是将布尔表达式的 **值** **反转** （也就是将 `0` 变为 `1` ，或者将 `1` 变为 `0`），请你返回达成目标需要的 **最少操作** 次数。

- 比方说，如果表达式 `expression = "1|1|(0&0)&1"` ，它的 **值** 为 `1|1|(0&0)&1 = 1|1|0&1 = 1|0&1 = 1&1 = 1` 。我们想要执行操作将 **新的** 表达式的值变成 `0` 。

可执行的 **操作** 如下：

- 将一个 `'1'` 变成一个 `'0'` 。
- 将一个 `'0'` 变成一个 `'1'` 。
- 将一个 `'&'` 变成一个 `'|'` 。
- 将一个 `'|'` 变成一个 `'&'` 。

**注意：**`'&'` 的 **运算优先级** 与 `'|'` **相同** 。计算表达式时，括号优先级 **最高** ，然后按照 **从左到右** 的顺序运算。

**示例 1：**

```
输入：expression = "1&(0|1)"
输出：1
解释：我们可以将 "1&(0|1)" 变成 "1&(0&1)" ，执行的操作为将一个 '|' 变成一个 '&' ，执行了 1 次操作。
新表达式的值为 0 。
```

**示例 2：**

```
输入：expression = "(0&0)&(0&0&0)"
输出：3
解释：我们可以将 "(0&0)&(0&0&0)" 变成 "(0|1)|(0&0&0)" ，执行了 3 次操作。
新表达式的值为 1 。
```

**示例 3：**

```
输入：expression = "(0|(1|0&1))"
输出：1
解释：我们可以将 "(0|(1|0&1))" 变成 "(0|(0|0&1))" ，执行了 1 次操作。
新表达式的值为 0 。
```

**提示：**

- `1 <= expression.length <= 105`
- `expression` 只包含 `'1'`，`'0'`，`'&'`，`'|'`，`'('` 和 `')'`
- 所有括号都有与之匹配的对应括号。
- 不会有空的括号（也就是说 `"()"` 不是 `expression` 的子字符串）。

## English Statement

You are given a **valid** boolean expression as a string `expression` consisting of the characters `'1'`,`'0'`,`'&'` (bitwise **AND** operator),`'|'` (bitwise **OR** operator),`'('`, and `')'`.

- For example, `"()1|1"` and `"(1)&()"` are **not valid** while `"1"`, `"(((1))|(0))"`, and `"1|(0&(1))"` are **valid** expressions.

Return *the **minimum cost** to change the final value of the expression*.

- For example, if `expression = "1|1|(0&0)&1"`, its **value** is `1|1|(0&0)&1 = 1|1|0&1 = 1|0&1 = 1&1 = 1`. We want to apply operations so that the **new** expression evaluates to `0`.

The **cost** of changing the final value of an expression is the **number of operations** performed on the expression. The types of **operations** are described as follows:

- Turn a `'1'` into a `'0'`.
- Turn a `'0'` into a `'1'`.
- Turn a `'&'` into a `'|'`.
- Turn a `'|'` into a `'&'`.

**Note:** `'&'` does **not** take precedence over `'|'` in the **order of calculation**. Evaluate parentheses **first**, then in **left-to-right** order.

**Example 1:**

```
Input: expression = "1&(0|1)"
Output: 1
Explanation: We can turn "1&(0|1)" into "1&(0&1)" by changing the '|' to a '&' using 1 operation.
The new expression evaluates to 0. 
```

**Example 2:**

```
Input: expression = "(0&0)&(0&0&0)"
Output: 3
Explanation: We can turn "(0&0)&(0&0&0)" into "(0|1)|(0&0&0)" using 3 operations.
The new expression evaluates to 1.
```

**Example 3:**

```
Input: expression = "(0|(1|0&1))"
Output: 1
Explanation: We can turn "(0|(1|0&1))" into "(0|(0|0&1))" using 1 operation.
The new expression evaluates to 0.
```

**Constraints:**

- `1 <= expression.length <= 105`
- `expression` only contains `'1'`,`'0'`,`'&'`,`'|'`,`'('`, and `')'`
- All parentheses are properly matched.
- There will be no empty parentheses (i.e: `"()"` is not a substring of `expression`).

## Hints

- How many possible states are there for a given expression?
- Is there a data structure that we can use to solve the problem optimally?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperationsToFlip(self, expression: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperationsToFlip(string expression) {
        
    }
};
```
