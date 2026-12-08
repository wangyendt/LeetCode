---
id: "282"
slug: "expression-add-operators"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","string","backtracking"]
ac_rate: 47.2571476575845
likes: 517
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/expression-add-operators/"
leetcode_com_url: "https://leetcode.com/problems/expression-add-operators/"
---

# 282. 给表达式添加运算符 / Expression Add Operators

## 中文题目

给定一个仅包含数字 `0-9` 的字符串 `num` 和一个目标值整数 `target` ，在 `num` 的数字之间添加 **二元** 运算符（不是一元）`+`、`-` 或 `*` ，返回 **所有** 能够得到 `target` 的表达式。

注意，返回表达式中的操作数 **不应该** 包含前导零。

**注意**，一个数字可以包含多个数位。

**示例 1:**

```
输入: num = "123", target = 6
输出: ["1+2+3", "1*2*3"] 
解释: “1*2*3” 和 “1+2+3” 的值都是6。
```

**示例 2:**

```
输入: num = "232", target = 8
输出: ["2*3+2", "2+3*2"]
解释: “2*3+2” 和 “2+3*2” 的值都是8。
```

**示例 3:**

```
输入: num = "3456237490", target = 9191
输出: []
解释: 表达式 “3456237490” 无法得到 9191 。
```

**提示：**

- `1 <= num.length <= 10`
- `num` 仅含数字
- `-231 <= target <= 231 - 1`

## English Statement

Given a string `num` that contains only digits and an integer `target`, return ***all possibilities** to insert the binary operators* `'+'`*,* `'-'`*, and/or* `'*'` *between the digits of* `num` *so that the resultant expression evaluates to the* `target` *value*.

Note that operands in the returned expressions **should not** contain leading zeros.

**Note** that a number can contain multiple digits.

**Example 1:**

```
Input: num = "123", target = 6
Output: ["1*2*3","1+2+3"]
Explanation: Both "1*2*3" and "1+2+3" evaluate to 6.
```

**Example 2:**

```
Input: num = "232", target = 8
Output: ["2*3+2","2+3*2"]
Explanation: Both "2*3+2" and "2+3*2" evaluate to 8.
```

**Example 3:**

```
Input: num = "3456237490", target = 9191
Output: []
Explanation: There are no expressions that can be created from "3456237490" to evaluate to 9191.
```

**Constraints:**

- `1 <= num.length <= 10`
- `num` consists of only digits.
- `-231 <= target <= 231 - 1`

## Hints

- Note that a number can contain multiple digits.
- Since the question asks us to find **all** of the valid expressions, we need a way to iterate over all of them. (**Hint:** Recursion!)
- We can keep track of the expression string and evaluate it at the very end. But that would take a lot of time. Can we keep track of the expression's value as well so as to avoid the evaluation at the very end of recursion?
- Think carefully about the multiply operator. It has a higher precedence than the addition and subtraction operators.   
   1 + 2 = 3   
   1 + 2 - 4 --> 3 - 4 --> -1   
   1 + 2 - 4 \* 12 --> -1 \* 12 --> -12 (WRONG!)   
   1 + 2 - 4 \* 12 --> -1 - (-4) + (-4 \* 12) --> 3 + (-48) --> -45 (CORRECT!)
- We simply need to keep track of the last operand in our expression and reverse it's effect on the expression's value while considering the multiply operator.

## Similar Questions

- [逆波兰表达式求值](https://leetcode.cn/problems/evaluate-reverse-polish-notation/) (Medium)
- [基本计算器](https://leetcode.cn/problems/basic-calculator/) (Hard)
- [基本计算器 II](https://leetcode.cn/problems/basic-calculator-ii/) (Medium)
- [为运算表达式设计优先级](https://leetcode.cn/problems/different-ways-to-add-parentheses/) (Medium)
- [目标和](https://leetcode.cn/problems/target-sum/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def addOperators(self, num: str, target: int) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> addOperators(string num, int target) {
        
    }
};
```
