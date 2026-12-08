---
id: "301"
slug: "remove-invalid-parentheses"
difficulty: "Hard"
category: "Algorithms"
tags: ["breadth-first-search","string","backtracking"]
ac_rate: 56.94753241059686
likes: 1042
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/remove-invalid-parentheses/"
leetcode_com_url: "https://leetcode.com/problems/remove-invalid-parentheses/"
---

# 301. 删除无效的括号 / Remove Invalid Parentheses

## 中文题目

给你一个由若干括号和字母组成的字符串 `s` ，删除最小数量的无效括号，使得输入的字符串有效。

返回所有可能的结果。答案可以按 **任意顺序** 返回。

**示例 1：**

```
输入：s = "()())()"
输出：["(())()","()()()"]
```

**示例 2：**

```
输入：s = "(a)())()"
输出：["(a())()","(a)()()"]
```

**示例 3：**

```
输入：s = ")("
输出：[""]
```

**提示：**

- `1 <= s.length <= 25`
- `s` 由小写英文字母以及括号 `'('` 和 `')'` 组成
- `s` 中至多含 `20` 个括号

## English Statement

Given a string `s` that contains parentheses and letters, remove the minimum number of invalid parentheses to make the input string valid.

Return *a list of **unique strings** that are valid with the minimum number of removals*. You may return the answer in **any order**.

**Example 1:**

```
Input: s = "()())()"
Output: ["(())()","()()()"]
```

**Example 2:**

```
Input: s = "(a)())()"
Output: ["(a())()","(a)()()"]
```

**Example 3:**

```
Input: s = ")("
Output: [""]
```

**Constraints:**

- `1 <= s.length <= 25`
- `s` consists of lowercase English letters and parentheses `'('` and `')'`.
- There will be at most `20` parentheses in `s`.

## Hints

- Since we do not know which brackets can be removed, we try all the options! We can use recursion.
- In the recursion, for each bracket, we can either use it or remove it.
- Recursion will generate all the valid parentheses strings but we want the ones with the least number of parentheses deleted.
- We can count the number of invalid brackets to be deleted and only generate the valid strings in the recursion.

## Similar Questions

- [有效的括号](https://leetcode.cn/problems/valid-parentheses/) (Easy)
- [使字符串平衡的最小交换次数](https://leetcode.cn/problems/minimum-number-of-swaps-to-make-the-string-balanced/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def removeInvalidParentheses(self, s: str) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> removeInvalidParentheses(string s) {
        
    }
};
```
