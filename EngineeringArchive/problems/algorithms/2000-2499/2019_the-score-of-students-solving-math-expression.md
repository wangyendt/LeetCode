---
id: "2019"
slug: "the-score-of-students-solving-math-expression"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","memoization","array","hash-table","math","string","dynamic-programming"]
ac_rate: 40.41628243973126
likes: 21
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/the-score-of-students-solving-math-expression/"
leetcode_com_url: "https://leetcode.com/problems/the-score-of-students-solving-math-expression/"
---

# 2019. 解出数学表达式的学生分数 / The Score of Students Solving Math Expression

## 中文题目

给你一个字符串 `s` ，它 **只** 包含数字 `0-9` ，加法运算符 `'+'` 和乘法运算符 `'*'` ，这个字符串表示一个 **合法** 的只含有 **个位数****数字** 的数学表达式（比方说 `3+5*2`）。有 `n` 位小学生将计算这个数学表达式，并遵循如下 **运算顺序** ：

1. 按照 **从左到右** 的顺序计算 **乘法** ，然后
2. 按照 **从左到右** 的顺序计算 **加法** 。

给你一个长度为 `n` 的整数数组 `answers` ，表示每位学生提交的答案。你的任务是给 `answer` 数组按照如下 **规则** 打分：

- 如果一位学生的答案 **等于** 表达式的正确结果，这位学生将得到 `5` 分。
- 否则，如果答案由 **一处或多处错误的运算顺序** 计算得到，那么这位学生能得到 `2` 分。
- 否则，这位学生将得到 `0` 分。

请你返回所有学生的分数和。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/09/17/student_solving_math.png)

```
输入：s = "7+3*1*2", answers = [20,13,42]
输出：7
解释：如上图所示，正确答案为 13 ，因此有一位学生得分为 5 分：[20,13,42] 。
一位学生可能通过错误的运算顺序得到结果 20 ：7+3=10，10*1=10，10*2=20 。所以这位学生得分为 2 分：[20,13,42] 。
所有学生得分分别为：[2,5,0] 。所有得分之和为 2+5+0=7 。
```

**示例 2：**

```
输入：s = "3+5*2", answers = [13,0,10,13,13,16,16]
输出：19
解释：表达式的正确结果为 13 ，所以有 3 位学生得到 5 分：[13,0,10,13,13,16,16] 。
学生可能通过错误的运算顺序得到结果 16 ：3+5=8，8*2=16 。所以两位学生得到 2 分：[13,0,10,13,13,16,16] 。
所有学生得分分别为：[5,0,0,5,5,2,2] 。所有得分之和为 5+0+0+5+5+2+2=19 。
```

**示例 3：**

```
输入：s = "6+0*1", answers = [12,9,6,4,8,6]
输出：10
解释：表达式的正确结果为 6 。
如果一位学生通过错误的运算顺序计算该表达式，结果仍为 6 。
根据打分规则，运算顺序错误的学生也将得到 5 分（因为他们仍然得到了正确的结果），而不是 2 分。
所有学生得分分别为：[0,0,5,0,0,5] 。所有得分之和为 10 分。
```

**提示：**

- `3 <= s.length <= 31`
- `s` 表示一个只包含 `0-9` ，`'+'` 和 `'*'` 的合法表达式。
- 表达式中所有整数运算数字都在闭区间 `[0, 9]` 以内。
- `1 <=` 数学表达式中所有运算符数目（`'+'` 和 `'*'`） `<= 15`
- 测试数据保证正确表达式结果在范围 `[0, 1000]` 以内。
- 测试用例保证乘法中间步骤中的值永远不会超过 `109`。
- `n == answers.length`
- `1 <= n <= 104`
- `0 <= answers[i] <= 1000`

## English Statement

You are given a string `s` that contains digits `0-9`, addition symbols `'+'`, and multiplication symbols `'*'` **only**, representing a **valid** math expression of **single digit numbers** (e.g., `3+5*2`). This expression was given to `n` elementary school students. The students were instructed to get the answer of the expression by following this **order of operations**:

1. Compute **multiplication**, reading from **left to right**; Then,
2. Compute **addition**, reading from **left to right**.

You are given an integer array `answers` of length `n`, which are the submitted answers of the students in no particular order. You are asked to grade the `answers`, by following these **rules**:

- If an answer **equals** the correct answer of the expression, this student will be rewarded `5` points;
- Otherwise, if the answer **could be interpreted** as if the student applied the operators **in the wrong order** but had **correct arithmetic**, this student will be rewarded `2` points;
- Otherwise, this student will be rewarded `0` points.

Return *the sum of the points of the students*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/09/17/student_solving_math.png)

```
Input: s = "7+3*1*2", answers = [20,13,42]
Output: 7
Explanation: As illustrated above, the correct answer of the expression is 13, therefore one student is rewarded 5 points: [20,13,42]
A student might have applied the operators in this wrong order: ((7+3)*1)*2 = 20. Therefore one student is rewarded 2 points: [20,13,42]
The points for the students are: [2,5,0]. The sum of the points is 2+5+0=7.
```

**Example 2:**

```
Input: s = "3+5*2", answers = [13,0,10,13,13,16,16]
Output: 19
Explanation: The correct answer of the expression is 13, therefore three students are rewarded 5 points each: [13,0,10,13,13,16,16]
A student might have applied the operators in this wrong order: ((3+5)*2 = 16. Therefore two students are rewarded 2 points: [13,0,10,13,13,16,16]
The points for the students are: [5,0,0,5,5,2,2]. The sum of the points is 5+0+0+5+5+2+2=19.
```

**Example 3:**

```
Input: s = "6+0*1", answers = [12,9,6,4,8,6]
Output: 10
Explanation: The correct answer of the expression is 6.
If a student had incorrectly done (6+0)*1, the answer would also be 6.
By the rules of grading, the students will still be rewarded 5 points (as they got the correct answer), not 2 points.
The points for the students are: [0,0,5,0,0,5]. The sum of the points is 10.
```

**Constraints:**

- `3 <= s.length <= 31`
- `s` represents a valid expression that contains only digits `0-9`, `'+'`, and `'*'` only.
- All the integer operands in the expression are in the **inclusive** range `[0, 9]`.
- `1 <=` The count of all operators (`'+'` and `'*'`) in the math expression `<= 15`
- Test data are generated such that the correct answer of the expression is in the range of `[0, 1000]`.
- Test data are generated such that value never exceeds 10<sup>9</sup> in intermediate steps of multiplication.
- `n == answers.length`
- `1 <= n <= 104`
- `0 <= answers[i] <= 1000`

## Hints

- The number of operators in the equation is less. Could you find the right answer then generate all possible answers using different orders of operations?
- Divide the equation into blocks separated by the operators, and use memoization on the results of blocks for optimization.
- Use set and the max limit of the answer for further optimization.

## Similar Questions

- [基本计算器](https://leetcode.cn/problems/basic-calculator/) (Hard)
- [为运算表达式设计优先级](https://leetcode.cn/problems/different-ways-to-add-parentheses/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def scoreOfStudents(self, s: str, answers: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int scoreOfStudents(string s, vector<int>& answers) {
        
    }
};
```
