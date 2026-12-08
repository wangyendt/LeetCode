---
id: "22"
slug: "generate-parentheses"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","dynamic-programming","backtracking","bracket-sequences"]
ac_rate: 79.05652931642156
likes: 4184
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/generate-parentheses/"
leetcode_com_url: "https://leetcode.com/problems/generate-parentheses/"
---

# 22. 括号生成 / Generate Parentheses

## 中文题目

数字 `n` 代表生成括号的对数，请你设计一个函数，用于能够生成所有可能的并且 **有效的** 括号组合。

**示例 1：**

```
输入：n = 3
输出：["((()))","(()())","(())()","()(())","()()()"]
```

**示例 2：**

```
输入：n = 1
输出：["()"]
```

**提示：**

- `1 <= n <= 8`

## English Statement

Given `n` pairs of parentheses, write a function to *generate all combinations of well-formed parentheses*.

**Example 1:**

```
Input: n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]
```

**Example 2:**

```
Input: n = 1
Output: ["()"]
```

**Constraints:**

- `1 <= n <= 8`

## Hints

_No hints available._

## Similar Questions

- [电话号码的字母组合](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/) (Medium)
- [有效的括号](https://leetcode.cn/problems/valid-parentheses/) (Easy)
- [判断一个括号字符串是否有效](https://leetcode.cn/problems/check-if-a-parentheses-string-can-be-valid/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> generateParenthesis(int n) {
        
    }
};
```
