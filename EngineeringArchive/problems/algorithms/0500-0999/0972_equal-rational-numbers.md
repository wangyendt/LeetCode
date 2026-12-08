---
id: "972"
slug: "equal-rational-numbers"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","string"]
ac_rate: 44.86229554033273
likes: 35
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/equal-rational-numbers/"
leetcode_com_url: "https://leetcode.com/problems/equal-rational-numbers/"
---

# 972. 相等的有理数 / Equal Rational Numbers

## 中文题目

给定两个字符串 `s` 和 `t` ，每个字符串代表一个非负有理数，只有当它们表示相同的数字时才返回 `true` 。字符串中可以使用括号来表示有理数的重复部分。

**有理数** 最多可以用三个部分来表示：*整数部分* `<IntegerPart>`、*小数非重复部分* `<NonRepeatingPart>` 和*小数重复部分* `<(><RepeatingPart><)>`。数字可以用以下三种方法之一来表示：

- `<IntegerPart>`

  - 例： `0` ,`12` 和 `123`
- `<IntegerPart><.><NonRepeatingPart>`

  - 例： ` 0.5 ,  ``1.` , `2.12` 和 `123.0001`
- `<IntegerPart><.><NonRepeatingPart><(><RepeatingPart><)>`

  - 例： `0.1(6)` ， `1.(9)`， `123.00(1212)`

十进制展开的重复部分通常在一对圆括号内表示。例如：

- `1 / 6 = 0.16666666... = 0.1(6) = 0.1666(6) = 0.166(66)`

**示例 1：**

```
输入：s = "0.(52)", t = "0.5(25)"
输出：true
解释：因为 "0.(52)" 代表 0.52525252...，而 "0.5(25)" 代表 0.52525252525.....，则这两个字符串表示相同的数字。
```

**示例 2：**

```
输入：s = "0.1666(6)", t = "0.166(66)"
输出：true
```

**示例 3：**

```
输入：s = "0.9(9)", t = "1."
输出：true
解释："0.9(9)" 代表 0.999999999... 永远重复，等于 1 。[有关说明，请参阅此链接]
"1." 表示数字 1，其格式正确：(IntegerPart) = "1" 且 (NonRepeatingPart) = "" 。
```

**提示：**

- 每个部分仅由数字组成。
- 整数部分 `<IntegerPart>` 不会以零开头。（零本身除外）
- ` 1 <= <IntegerPart>.length <= 4  `
- ` 0 <= <NonRepeatingPart>.length <= 4  `
- ` 1 <= <RepeatingPart>.length <= 4  `

​​​​​

## English Statement

Given two strings `s` and `t`, each of which represents a non-negative rational number, return `true` if and only if they represent the same number. The strings may use parentheses to denote the repeating part of the rational number.

A **rational number** can be represented using up to three parts: `<IntegerPart>`, `<NonRepeatingPart>`, and a `<RepeatingPart>`. The number will be represented in one of the following three ways:

- `<IntegerPart>`

  - For example, `12`, `0`, and `123`.
- `<IntegerPart><.><NonRepeatingPart>`

  - For example, `0.5`, `1.`, `2.12`, and `123.0001`.
- `<IntegerPart><.><NonRepeatingPart><(><RepeatingPart><)>`

  - For example, `0.1(6)`, `1.(9)`, `123.00(1212)`.

The repeating portion of a decimal expansion is conventionally denoted within a pair of round brackets. For example:

- `1/6 = 0.16666666... = 0.1(6) = 0.1666(6) = 0.166(66)`.

**Example 1:**

```
Input: s = "0.(52)", t = "0.5(25)"
Output: true
Explanation: Because "0.(52)" represents 0.52525252..., and "0.5(25)" represents 0.52525252525..... , the strings represent the same number.
```

**Example 2:**

```
Input: s = "0.1666(6)", t = "0.166(66)"
Output: true
```

**Example 3:**

```
Input: s = "0.9(9)", t = "1."
Output: true
Explanation: "0.9(9)" represents 0.999999999... repeated forever, which equals 1.  [See this link for an explanation.]
"1." represents the number 1, which is formed correctly: (IntegerPart) = "1" and (NonRepeatingPart) = "".
```

**Constraints:**

- Each part consists only of digits.
- The `<IntegerPart>` does not have leading zeros (except for the zero itself).
- `1 <= <IntegerPart>.length <= 4`
- `0 <= <NonRepeatingPart>.length <= 4`
- `1 <= <RepeatingPart>.length <= 4`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isRationalEqual(self, s: str, t: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isRationalEqual(string s, string t) {
        
    }
};
```
