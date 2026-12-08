---
id: "770"
slug: "basic-calculator-iv"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","recursion","hash-table","math","string"]
ac_rate: 55.26588397790055
likes: 66
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/basic-calculator-iv/"
leetcode_com_url: "https://leetcode.com/problems/basic-calculator-iv/"
---

# 770. 基本计算器 IV / Basic Calculator IV

## 中文题目

给定一个表达式如 `expression = "e + 8 - a + 5"` 和一个求值映射，如 `{"e": 1}`（给定的形式为 `evalvars = ["e"]` 和 `evalints = [1]`），返回表示简化表达式的标记列表，例如 `["-1*a","14"]`

- 表达式交替使用块和符号，每个块和符号之间有一个空格。
- 块要么是括号中的表达式，要么是变量，要么是非负整数。
- 变量是一个由小写字母组成的字符串（不包括数字）。请注意，变量可以是多个字母，并注意变量从不具有像 `"2x"` 或 `"-x"` 这样的前导系数或一元运算符 。

表达式按通常顺序进行求值：先是括号，然后求乘法，再计算加法和减法。

- 例如，`expression = "1 + 2 * 3"` 的答案是 `["7"]`。

输出格式如下：

- 对于系数非零的每个自变量项，我们按字典排序的顺序将自变量写在一个项中。

  - 例如，我们永远不会写像 `“b*a*c”` 这样的项，只写 `“a*b*c”`。
- 项的次数等于被乘的自变量的数目，并计算重复项。我们先写出答案的最大次数项，用字典顺序打破关系，此时忽略词的前导系数。

  - 例如，`"a*a*b*c"` 的次数为 4。
- 项的前导系数直接放在左边，用星号将它与变量分隔开(如果存在的话)。前导系数 1 仍然要打印出来。
- 格式良好的一个示例答案是 `["-2*a*a*a", "3*a*a*b", "3*b*b", "4*a", "5*c", "-6"]` 。
- 系数为 `0` 的项（包括常数项）不包括在内。

  - 例如，`“0”` 的表达式输出为 `[]` 。

**注意：**你可以假设给定的表达式均有效。所有中间结果都在区间 `[-231, 231 - 1]` 内。

**示例 1：**

```
输入：expression = "e + 8 - a + 5", evalvars = ["e"], evalints = [1]
输出：["-1*a","14"]
```

**示例 2：**

```
输入：expression = "e - 8 + temperature - pressure",
evalvars = ["e", "temperature"], evalints = [1, 12]
输出：["-1*pressure","5"]
```

**示例 3：**

```
输入：expression = "(e + 8) * (e - 8)", evalvars = [], evalints = []
输出：["1*e*e","-64"]
```

**提示：**

- `1 <= expression.length <= 250`
- `expression` 由小写英文字母，数字 `'+'`, `'-'`, `'*'`, `'('`, `')'`, `' '` 组成
- `expression` 不包含任何前空格或后空格
- `expression` 中的所有符号都用一个空格隔开
- `0 <= evalvars.length <= 100`
- `1 <= evalvars[i].length <= 20`
- `evalvars[i]` 由小写英文字母组成
- `evalints.length == evalvars.length`
- `-100 <= evalints[i] <= 100`

## English Statement

Given an expression such as `expression = "e + 8 - a + 5"` and an evaluation map such as `{"e": 1}` (given in terms of `evalvars = ["e"]` and `evalints = [1]`), return a list of tokens representing the simplified expression, such as `["-1*a","14"]`

- An expression alternates chunks and symbols, with a space separating each chunk and symbol.
- A chunk is either an expression in parentheses, a variable, or a non-negative integer.
- A variable is a string of lowercase letters (not including digits.) Note that variables can be multiple letters, and note that variables never have a leading coefficient or unary operator like `"2x"` or `"-x"`.

Expressions are evaluated in the usual order: brackets first, then multiplication, then addition and subtraction.

- For example, `expression = "1 + 2 * 3"` has an answer of `["7"]`.

The format of the output is as follows:

- For each term of free variables with a non-zero coefficient, we write the free variables within a term in sorted order lexicographically.

  - For example, we would never write a term like `"b*a*c"`, only `"a*b*c"`.
- Terms have degrees equal to the number of free variables being multiplied, counting multiplicity. We write the largest degree terms of our answer first, breaking ties by lexicographic order ignoring the leading coefficient of the term.

  - For example, `"a*a*b*c"` has degree `4`.
- The leading coefficient of the term is placed directly to the left with an asterisk separating it from the variables (if they exist.) A leading coefficient of 1 is still printed.
- An example of a well-formatted answer is `["-2*a*a*a", "3*a*a*b", "3*b*b", "4*a", "5*c", "-6"]`.
- Terms (including constant terms) with coefficient `0` are not included.

  - For example, an expression of `"0"` has an output of `[]`.

**Note:** You may assume that the given expression is always valid. All intermediate results will be in the range of `[-231, 231 - 1]`.

**Example 1:**

```
Input: expression = "e + 8 - a + 5", evalvars = ["e"], evalints = [1]
Output: ["-1*a","14"]
```

**Example 2:**

```
Input: expression = "e - 8 + temperature - pressure", evalvars = ["e", "temperature"], evalints = [1, 12]
Output: ["-1*pressure","5"]
```

**Example 3:**

```
Input: expression = "(e + 8) * (e - 8)", evalvars = [], evalints = []
Output: ["1*e*e","-64"]
```

**Constraints:**

- `1 <= expression.length <= 250`
- `expression` consists of lowercase English letters, digits, `'+'`, `'-'`, `'*'`, `'('`, `')'`, `' '`.
- `expression` does not contain any leading or trailing spaces.
- All the tokens in `expression` are separated by a single space.
- `0 <= evalvars.length <= 100`
- `1 <= evalvars[i].length <= 20`
- `evalvars[i]` consists of lowercase English letters.
- `evalints.length == evalvars.length`
- `-100 <= evalints[i] <= 100`

## Hints

- One way is with a Polynomial class. For example, \* \`Poly:add(this, that)\` returns the result of \`this + that\`. \* \`Poly:sub(this, that)\` returns the result of \`this - that\`. \* \`Poly:mul(this, that)\` returns the result of \`this \* that\`. \* \`Poly:evaluate(this, evalmap)\` returns the polynomial after replacing all free variables with constants as specified by \`evalmap\`. \* \`Poly:toList(this)\` returns the polynomial in the correct output format. \* \`Solution::combine(left, right, symbol)\` returns the result of applying the binary operator represented by \`symbol\` to \`left\` and \`right\`. \* \`Solution::make(expr)\` makes a new \`Poly\` represented by either the constant or free variable specified by \`expr\`. \* \`Solution::parse(expr)\` parses an expression into a new \`Poly\`.

## Similar Questions

- [Lisp 语法解析](https://leetcode.cn/problems/parse-lisp-expression/) (Hard)
- [基本计算器 III](https://leetcode.cn/problems/basic-calculator-iii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def basicCalculatorIV(self, expression: str, evalvars: list[str], evalints: list[int]) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> basicCalculatorIV(string expression, vector<string>& evalvars, vector<int>& evalints) {
        
    }
};
```
