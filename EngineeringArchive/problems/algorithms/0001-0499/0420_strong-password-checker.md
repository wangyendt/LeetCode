---
id: "420"
slug: "strong-password-checker"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","string","heap-priority-queue"]
ac_rate: 38.46309106589112
likes: 229
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/strong-password-checker/"
leetcode_com_url: "https://leetcode.com/problems/strong-password-checker/"
---

# 420. 强密码检验器 / Strong Password Checker

## 中文题目

满足以下条件的密码被认为是强密码：

- 由至少 `6` 个，至多 `20` 个字符组成。
- 包含至少 **一个小写** 字母，至少 **一个大写** 字母，和至少 **一个数字** 。
- 不包含连续三个重复字符 (比如 `"Baaabb0"` 是弱密码, 但是 `"Baaba0"` 是强密码)。

给你一个字符串 `password` ，返回 *将 `password` 修改到满足强密码条件需要的最少修改步数。如果 `password` 已经是强密码，则返回 `0` 。*

在一步修改操作中，你可以：

- 插入一个字符到 `password` ，
- 从 `password` 中删除一个字符，或
- 用另一个字符来替换 `password` 中的某个字符。

**示例 1：**

```
输入：password = "a"
输出：5
```

**示例 2：**

```
输入：password = "aA1"
输出：3
```

**示例 3：**

```
输入：password = "1337C0d3"
输出：0
```

**提示：**

- `1 <= password.length <= 50`
- `password` 由字母、数字、点 `'.'` 或者感叹号 `'!'` 组成

## English Statement

A password is considered strong if the below conditions are all met:

- It has at least `6` characters and at most `20` characters.
- It contains at least **one lowercase** letter, at least **one uppercase** letter, and at least **one digit**.
- It does not contain three repeating characters in a row (i.e., `"Baaabb0"` is weak, but `"Baaba0"` is strong).

Given a string `password`, return *the minimum number of steps required to make `password` strong. if `password` is already strong, return `0`.*

In one step, you can:

- Insert one character to `password`,
- Delete one character from `password`, or
- Replace one character of `password` with another character.

**Example 1:**

```
Input: password = "a"
Output: 5
```

**Example 2:**

```
Input: password = "aA1"
Output: 3
```

**Example 3:**

```
Input: password = "1337C0d3"
Output: 0
```

**Constraints:**

- `1 <= password.length <= 50`
- `password` consists of letters, digits, dot `'.'` or exclamation mark `'!'`.

## Hints

_No hints available._

## Similar Questions

- [强密码检验器 II](https://leetcode.cn/problems/strong-password-checker-ii/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int strongPasswordChecker(string password) {
        
    }
};
```
