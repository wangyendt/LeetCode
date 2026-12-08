---
id: "241"
slug: "different-ways-to-add-parentheses"
difficulty: "Medium"
category: "Algorithms"
tags: ["recursion","memoization","math","string","dynamic-programming","bracket-sequences"]
ac_rate: 75.26469569408256
likes: 953
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/different-ways-to-add-parentheses/"
leetcode_com_url: "https://leetcode.com/problems/different-ways-to-add-parentheses/"
---

# 241. 为运算表达式设计优先级 / Different Ways to Add Parentheses

## 中文题目

给你一个由数字和运算符组成的字符串 `expression` ，按不同优先级组合数字和运算符，计算并返回所有可能组合的结果。你可以 **按任意顺序** 返回答案。

生成的测试用例满足其对应输出值符合 32 位整数范围，不同结果的数量不超过 `104` 。

**示例 1：**

```
输入：expression = "2-1-1"
输出：[0,2]
解释：
((2-1)-1) = 0 
(2-(1-1)) = 2
```

**示例 2：**

```
输入：expression = "2*3-4*5"
输出：[-34,-14,-10,-10,10]
解释：
(2*(3-(4*5))) = -34 
((2*3)-(4*5)) = -14 
((2*(3-4))*5) = -10 
(2*((3-4)*5)) = -10 
(((2*3)-4)*5) = 10
```

**提示：**

- `1 <= expression.length <= 20`
- `expression` 由数字和算符 `'+'`、`'-'` 和 `'*'` 组成。
- 输入表达式中的所有整数值在范围 `[0, 99]`
- 输入表达式中的所有整数都没有前导 `'-'` 或 `'+'` 表示符号。

## English Statement

Given a string `expression` of numbers and operators, return *all possible results from computing all the different possible ways to group numbers and operators*. You may return the answer in **any order**.

The test cases are generated such that the output values fit in a 32-bit integer and the number of different results does not exceed `104`.

**Example 1:**

```
Input: expression = "2-1-1"
Output: [0,2]
Explanation:
((2-1)-1) = 0 
(2-(1-1)) = 2
```

**Example 2:**

```
Input: expression = "2*3-4*5"
Output: [-34,-14,-10,-10,10]
Explanation:
(2*(3-(4*5))) = -34 
((2*3)-(4*5)) = -14 
((2*(3-4))*5) = -10 
(2*((3-4)*5)) = -10 
(((2*3)-4)*5) = 10
```

**Constraints:**

- `1 <= expression.length <= 20`
- `expression` consists of digits and the operator `'+'`, `'-'`, and `'*'`.
- All the integer values in the input expression are in the range `[0, 99]`.
- The integer values in the input expression do not have a leading `'-'` or `'+'` denoting the sign.

## Hints

_No hints available._

## Similar Questions

- [不同的二叉搜索树 II](https://leetcode.cn/problems/unique-binary-search-trees-ii/) (Medium)
- [基本计算器](https://leetcode.cn/problems/basic-calculator/) (Hard)
- [给表达式添加运算符](https://leetcode.cn/problems/expression-add-operators/) (Hard)
- [解出数学表达式的学生分数](https://leetcode.cn/problems/the-score-of-students-solving-math-expression/) (Hard)
- [向表达式添加括号后的最小结果](https://leetcode.cn/problems/minimize-result-by-adding-parentheses-to-expression/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def diffWaysToCompute(self, expression: str) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> diffWaysToCompute(string expression) {
        
    }
};
```
