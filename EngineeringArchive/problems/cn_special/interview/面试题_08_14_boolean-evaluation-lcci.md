---
id: "面试题 08.14"
slug: "boolean-evaluation-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["memoization","string","dynamic-programming"]
ac_rate: 50.99913476988999
likes: 106
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/boolean-evaluation-lcci/"
leetcode_com_url: "https://leetcode.com/problems/boolean-evaluation-lcci/"
---

# 面试题 08.14. 布尔运算 / Boolean Evaluation LCCI

## 中文题目

给定一个布尔表达式和一个期望的布尔结果 result，布尔表达式由 `0` (false)、`1` (true)、`&` (AND)、 `|` (OR) 和 `^` (XOR) 符号组成。实现一个函数，算出有几种可使该表达式得出 result 值的括号方法。

**示例 1：**

```
输入：s = "1^0|0|1", result = 0

输出：2
解释：两种可能的括号方法是
1^(0|(0|1))
1^((0|0)|1)
```

**示例 2：**

```
输入：s = "0&0&0&1^1|0", result = 1

输出：10
```

**提示：**

- 运算符的数量不超过 19 个

## English Statement

Given a boolean expression consisting of the symbols `0` (false), `1` (true), `&` (AND), `|` (OR), and `^` (XOR), and a desired boolean result value result, implement a function to count the number of ways of parenthesizing the expression such that it evaluates to result.

**Example 1:**

```
Input: s = "1^0|0|1", result = 0

Output: 2
Explanation: Two possible parenthesizing ways are:
1^(0|(0|1))
1^((0|0)|1)
```

**Example 2:**

```
Input: s = "0&0&0&1^1|0", result = 1

Output: 10
```

**Note:**

- There are no more than 19 operators in `s`.

## Hints

- 我们能试试所有的可能性吗？这看起来像什么？
- 我们可以把每种可能性都看作是每个可以放置括号的地方。这意味着围绕每个操作符，使表达式在运算符上被分割。基线条件是什么？
- 基本情况是我们有一个值，1或0。
- 如果你的代码看起来很长，有很多的if（基于每个可能的操作符、“目标”布尔结果和左/右侧），考虑不同部分之间的关系。尽量简化代码。它不需要大量复杂的if语句。例如，考虑OR与AND的表达式。两者可能都需要知道计算结果为true的数量。看看你可以重用哪些代码。
- 着眼于你的递归上。有重复调用吗？可以将结果存起来吗？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countEval(self, s: str, result: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countEval(string s, int result) {
        
    }
};
```
