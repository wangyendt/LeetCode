---
id: "921"
slug: "minimum-add-to-make-parentheses-valid"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","string","bracket-sequences"]
ac_rate: 73.58662250069841
likes: 297
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-add-to-make-parentheses-valid/"
leetcode_com_url: "https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/"
---

# 921. 使括号有效的最少添加 / Minimum Add to Make Parentheses Valid

## 中文题目

只有满足下面几点之一，括号字符串才是有效的：

- 它是一个空字符串，或者
- 它可以被写成 `AB` （`A` 与 `B` 连接）, 其中 `A` 和 `B` 都是有效字符串，或者
- 它可以被写作 `(A)`，其中 `A` 是有效字符串。

给定一个括号字符串 `s` ，在每一次操作中，你都可以在字符串的任何位置插入一个括号

- 例如，如果 `s = "()))"` ，你可以插入一个开始括号为 `"(()))"` 或结束括号为 `"())))"` 。

返回 *为使结果字符串 `s` 有效而必须添加的最少括号数*。

**示例 1：**

```
输入：s = "())"
输出：1
```

**示例 2：**

```
输入：s = "((("
输出：3
```

**提示：**

- `1 <= s.length <= 1000`
- `s` 只包含 `'('` 和 `')'` 字符。

## English Statement

A parentheses string is valid if and only if:

- It is the empty string,
- It can be written as `AB` (`A` concatenated with `B`), where `A` and `B` are valid strings, or
- It can be written as `(A)`, where `A` is a valid string.

You are given a parentheses string `s`. In one move, you can insert a parenthesis at any position of the string.

- For example, if `s = "()))"`, you can insert an opening parenthesis to be `"(()))"` or a closing parenthesis to be `"())))"`.

Return *the minimum number of moves required to make* `s` *valid*.

**Example 1:**

```
Input: s = "())"
Output: 1
```

**Example 2:**

```
Input: s = "((("
Output: 3
```

**Constraints:**

- `1 <= s.length <= 1000`
- `s[i]` is either `'('` or `')'`.

## Hints

_No hints available._

## Similar Questions

- [使字符串平衡的最小交换次数](https://leetcode.cn/problems/minimum-number-of-swaps-to-make-the-string-balanced/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minAddToMakeValid(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minAddToMakeValid(string s) {
        
    }
};
```
