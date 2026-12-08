---
id: "736"
slug: "parse-lisp-expression"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","recursion","hash-table","string"]
ac_rate: 64.47016918967053
likes: 195
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/parse-lisp-expression/"
leetcode_com_url: "https://leetcode.com/problems/parse-lisp-expression/"
---

# 736. Lisp 语法解析 / Parse Lisp Expression

## 中文题目

给你一个类似 Lisp 语句的字符串表达式 `expression`，求出其计算结果。

表达式语法如下所示:

- 表达式可以为整数，**let** 表达式，**add** 表达式，**mult** 表达式，或赋值的变量。表达式的结果总是一个整数。
- (整数可以是正整数、负整数、0)
- **let** 表达式采用 `"(let v1 e1 v2 e2 ... vn en expr)"` 的形式，其中 `let` 总是以字符串 `"let"`来表示，接下来会跟随一对或多对交替的变量和表达式，也就是说，第一个变量 `v1`被分配为表达式 `e1` 的值，第二个变量 `v2` 被分配为表达式 `e2` 的值，**依次类推**；最终 `let` 表达式的值为 `expr`表达式的值。
- **add** 表达式表示为 `"(add e1 e2)"` ，其中 `add` 总是以字符串 `"add"` 来表示，该表达式总是包含两个表达式 `e1`、`e2` ，最终结果是 `e1` 表达式的值与 `e2` 表达式的值之 **和** 。
- **mult** 表达式表示为 `"(mult e1 e2)"` ，其中 `mult` 总是以字符串 `"mult"` 表示，该表达式总是包含两个表达式 `e1`、`e2`，最终结果是 `e1` 表达式的值与 `e2` 表达式的值之 **积** 。
- 在该题目中，变量名以小写字符开始，之后跟随 0 个或多个小写字符或数字。为了方便，`"add"` ，`"let"` ，`"mult"` 会被定义为 "关键字" ，不会用作变量名。
- 最后，要说一下作用域的概念。计算变量名所对应的表达式时，在计算上下文中，首先检查最内层作用域（按括号计），然后按顺序依次检查外部作用域。测试用例中每一个表达式都是合法的。有关作用域的更多详细信息，请参阅示例。

**示例 1：**

```
输入：expression = "(let x 2 (mult x (let x 3 y 4 (add x y))))"
输出：14
解释：
计算表达式 (add x y), 在检查变量 x 值时，
在变量的上下文中由最内层作用域依次向外检查。
首先找到 x = 3, 所以此处的 x 值是 3 。
```

**示例 2：**

```
输入：expression = "(let x 3 x 2 x)"
输出：2
解释：let 语句中的赋值运算按顺序处理即可。
```

**示例 3：**

```
输入：expression = "(let x 1 y 2 x (add x y) (add x y))"
输出：5
解释：
第一个 (add x y) 计算结果是 3，并且将此值赋给了 x 。 
第二个 (add x y) 计算结果是 3 + 2 = 5 。
```

**提示：**

- `1 <= expression.length <= 2000`
- `exprssion` 中不含前导和尾随空格
- `expressoin` 中的不同部分（token）之间用单个空格进行分隔
- 答案和所有中间计算结果都符合 **32-bit** 整数范围
- 测试用例中的表达式均为合法的且最终结果为整数

## English Statement

You are given a string expression representing a Lisp-like expression to return the integer value of.

The syntax for these expressions is given as follows.

- An expression is either an integer, let expression, add expression, mult expression, or an assigned variable. Expressions always evaluate to a single integer.
- (An integer could be positive or negative.)
- A let expression takes the form `"(let v1 e1 v2 e2 ... vn en expr)"`, where let is always the string `"let"`, then there are one or more pairs of alternating variables and expressions, meaning that the first variable `v1` is assigned the value of the expression `e1`, the second variable `v2` is assigned the value of the expression `e2`, and so on sequentially; and then the value of this let expression is the value of the expression `expr`.
- An add expression takes the form `"(add e1 e2)"` where add is always the string `"add"`, there are always two expressions `e1`, `e2` and the result is the addition of the evaluation of `e1` and the evaluation of `e2`.
- A mult expression takes the form `"(mult e1 e2)"` where mult is always the string `"mult"`, there are always two expressions `e1`, `e2` and the result is the multiplication of the evaluation of e1 and the evaluation of e2.
- For this question, we will use a smaller subset of variable names. A variable starts with a lowercase letter, then zero or more lowercase letters or digits. Additionally, for your convenience, the names `"add"`, `"let"`, and `"mult"` are protected and will never be used as variable names.
- Finally, there is the concept of scope. When an expression of a variable name is evaluated, within the context of that evaluation, the innermost scope (in terms of parentheses) is checked first for the value of that variable, and then outer scopes are checked sequentially. It is guaranteed that every expression is legal. Please see the examples for more details on the scope.

**Example 1:**

```
Input: expression = "(let x 2 (mult x (let x 3 y 4 (add x y))))"
Output: 14
Explanation: In the expression (add x y), when checking for the value of the variable x,
we check from the innermost scope to the outermost in the context of the variable we are trying to evaluate.
Since x = 3 is found first, the value of x is 3.
```

**Example 2:**

```
Input: expression = "(let x 3 x 2 x)"
Output: 2
Explanation: Assignment in let statements is processed sequentially.
```

**Example 3:**

```
Input: expression = "(let x 1 y 2 x (add x y) (add x y))"
Output: 5
Explanation: The first (add x y) evaluates as 3, and is assigned to x.
The second (add x y) evaluates as 3+2 = 5.
```

**Constraints:**

- `1 <= expression.length <= 2000`
- There are no leading or trailing spaces in `expression`.
- All tokens are separated by a single space in `expression`.
- The answer and all intermediate calculations of that answer are guaranteed to fit in a **32-bit** integer.
- The expression is guaranteed to be legal and evaluate to an integer.

## Hints

- \* If the expression starts with a digit or '-', it's an integer: return it. \* If the expression starts with a letter, it's a variable. Recall it by checking the current scope in reverse order. \* Otherwise, group the tokens (variables or expressions) within this expression by counting the "balance" \`bal\` of the occurrences of \`'('\` minus the number of occurrences of \`')'\`. When the balance is zero, we have ended a token. For example, \`(add 1 (add 2 3))\` should have tokens \`'1'\` and \`'(add 2 3)'\`. \* For add and mult expressions, evaluate each token and return the addition or multiplication of them. \* For let expressions, evaluate each expression sequentially and assign it to the variable in the current scope, then return the evaluation of the final expression.

## Similar Questions

- [三元表达式解析器](https://leetcode.cn/problems/ternary-expression-parser/) (Medium)
- [原子的数量](https://leetcode.cn/problems/number-of-atoms/) (Hard)
- [基本计算器 IV](https://leetcode.cn/problems/basic-calculator-iv/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def evaluate(self, expression: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int evaluate(string expression) {
        
    }
};
```
