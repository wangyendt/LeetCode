---
id: "640"
slug: "solve-the-equation"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","string","linear-algebra","simulation"]
ac_rate: 44.45082158875922
likes: 228
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/solve-the-equation/"
leetcode_com_url: "https://leetcode.com/problems/solve-the-equation/"
---

# 640. 求解方程 / Solve the Equation

## 中文题目

求解一个给定的方程，将`x`以字符串 `"x=#value"` 的形式返回。该方程仅包含 `'+'` ， `'-'` 操作，变量 `x` 和其对应系数。

如果方程没有解或存在的解不为整数，请返回 `"No solution"` 。如果方程有无限解，则返回 `“Infinite solutions”` 。

题目保证，如果方程中只有一个解，则 'x' 的值是一个整数。

**示例 1：**

```
输入: equation = "x+5-3+x=6+x-2"
输出: "x=2"
```

**示例 2:**

```
输入: equation = "x=x"
输出: "Infinite solutions"
```

**示例 3:**

```
输入: equation = "2x=x"
输出: "x=0"
```

**提示:**

- `3 <= equation.length <= 1000`
- `equation` 只有一个 `'='`.
- 方程由绝对值在 `[0, 100]` 范围内且无任何前导零的整数和变量 `'x'` 组成。​​​

## English Statement

Solve a given equation and return the value of `'x'` in the form of a string `"x=#value"`. The equation contains only `'+'`, `'-'` operation, the variable `'x'` and its coefficient. You should return `"No solution"` if there is no solution for the equation, or `"Infinite solutions"` if there are infinite solutions for the equation.

If there is exactly one solution for the equation, we ensure that the value of `'x'` is an integer.

**Example 1:**

```
Input: equation = "x+5-3+x=6+x-2"
Output: "x=2"
```

**Example 2:**

```
Input: equation = "x=x"
Output: "Infinite solutions"
```

**Example 3:**

```
Input: equation = "2x=x"
Output: "x=0"
```

**Constraints:**

- `3 <= equation.length <= 1000`
- `equation` has exactly one `'='`.
- `equation` consists of integers with an absolute value in the range `[0, 100]` without any leading zeros, and the variable `'x'`.
- The input is generated that if there is a single solution, it will be an integer.

## Hints

_No hints available._

## Similar Questions

- [分数加减运算](https://leetcode.cn/problems/fraction-addition-and-subtraction/) (Medium)
- [向表达式添加括号后的最小结果](https://leetcode.cn/problems/minimize-result-by-adding-parentheses-to-expression/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def solveEquation(self, equation: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string solveEquation(string equation) {
        
    }
};
```
