---
id: "20"
slug: "valid-parentheses"
difficulty: "Easy"
category: "Algorithms"
tags: ["stack","string","bracket-sequences"]
ac_rate: 46.00772507578714
likes: 5078
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/valid-parentheses/"
leetcode_com_url: "https://leetcode.com/problems/valid-parentheses/"
---

# 20. 有效的括号 / Valid Parentheses

## 中文题目

给定一个只包括 `'('`，`')'`，`'{'`，`'}'`，`'['`，`']'` 的字符串 `s` ，判断字符串是否有效。

有效字符串需满足：

1. 左括号必须用相同类型的右括号闭合。
2. 左括号必须以正确的顺序闭合。
3. 每个右括号都有一个对应的相同类型的左括号。

**示例 1：**

**输入：**s = "()"

**输出：**true

**示例 2：**

**输入：**s = "()\[\]{}"

**输出：**true

**示例 3：**

**输入：**s = "(\]"

**输出：**false

**示例 4：**

**输入：**s = "(\[\])"

**输出：**true

**示例 5：**

**输入：**s = "(\[)\]"

**输出：**false

**提示：**

- `1 <= s.length <= 104`
- `s` 仅由括号 `'()[]{}'` 组成

## English Statement

Given a string `s` containing just the characters `'('`, `')'`, `'{'`, `'}'`, `'['` and `']'`, determine if the input string is valid.

An input string is valid if:

1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.

**Example 1:**

**Input:** s = "()"

**Output:** true

**Example 2:**

**Input:** s = "()\[\]{}"

**Output:** true

**Example 3:**

**Input:** s = "(\]"

**Output:** false

**Example 4:**

**Input:** s = "(\[\])"

**Output:** true

**Example 5:**

**Input:** s = "(\[)\]"

**Output:** false

**Constraints:**

- `1 <= s.length <= 104`
- `s` consists of parentheses only `'()[]{}'`.

## Hints

- Use a stack of characters.
- When you encounter an opening bracket, push it to the top of the stack.
- When you encounter a closing bracket, check if the top of the stack was the opening for it. If yes, pop it from the stack. Otherwise, return false.

## Similar Questions

- [括号生成](https://leetcode.cn/problems/generate-parentheses/) (Medium)
- [最长有效括号](https://leetcode.cn/problems/longest-valid-parentheses/) (Hard)
- [删除无效的括号](https://leetcode.cn/problems/remove-invalid-parentheses/) (Hard)
- [检查替换后的词是否有效](https://leetcode.cn/problems/check-if-word-is-valid-after-substitutions/) (Medium)
- [判断一个括号字符串是否有效](https://leetcode.cn/problems/check-if-a-parentheses-string-can-be-valid/) (Medium)
- [移动片段得到字符串](https://leetcode.cn/problems/move-pieces-to-obtain-a-string/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def isValid(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isValid(string s) {
        
    }
};
```
