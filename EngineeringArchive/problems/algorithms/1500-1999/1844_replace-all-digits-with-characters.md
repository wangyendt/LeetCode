---
id: "1844"
slug: "replace-all-digits-with-characters"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 80.0622005547617
likes: 29
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/replace-all-digits-with-characters/"
leetcode_com_url: "https://leetcode.com/problems/replace-all-digits-with-characters/"
---

# 1844. 将所有数字用字符替换 / Replace All Digits with Characters

## 中文题目

给你一个下标从 **0** 开始的字符串 `s` ，它的 **偶数** 下标处为小写英文字母，**奇数** 下标处为数字。

定义一个函数 `shift(c, x)` ，其中 `c` 是一个字符且 `x` 是一个数字，函数返回字母表中 `c` 后面第 `x` 个字符。

- 比方说，`shift('a', 5) = 'f'` 和 `shift('x', 0) = 'x'` 。

对于每个 **奇数** 下标 `i` ，你需要将数字 `s[i]` 用 `shift(s[i-1], s[i])` 替换。

请你替换所有数字以后，将字符串 `s` 返回。题目 **保证** `shift(s[i-1], s[i])` 不会超过 `'z'` 。

**示例 1：**

```
输入：s = "a1c1e1"
输出："abcdef"
解释：数字被替换结果如下：
- s[1] -> shift('a',1) = 'b'
- s[3] -> shift('c',1) = 'd'
- s[5] -> shift('e',1) = 'f'
```

**示例 2：**

```
输入：s = "a1b2c3d4e"
输出："abbdcfdhe"
解释：数字被替换结果如下：
- s[1] -> shift('a',1) = 'b'
- s[3] -> shift('b',2) = 'd'
- s[5] -> shift('c',3) = 'f'
- s[7] -> shift('d',4) = 'h'
```

**提示：**

- `1 <= s.length <= 100`
- `s` 只包含小写英文字母和数字。
- 对所有 **奇数** 下标处的 `i` ，满足 `shift(s[i-1], s[i]) <= 'z'` 。

## English Statement

You are given a **0-indexed** string `s` that has lowercase English letters in its **even** indices and digits in its **odd** indices.

You must perform an operation `shift(c, x)`, where `c` is a character and `x` is a digit, that returns the `xth` character after `c`.

- For example, `shift('a', 5) = 'f'` and `shift('x', 0) = 'x'`.

For every **odd** index `i`, you want to replace the digit `s[i]` with the result of the `shift(s[i-1], s[i])` operation.

Return `s` after replacing all digits. It is **guaranteed** that `shift(s[i-1], s[i])` will never exceed `'z'`.

**Note** that `shift(c, x)` is **not** a preloaded function, but an operation *to be implemented* as part of the solution.

**Example 1:**

```
Input: s = "a1c1e1"
Output: "abcdef"
Explanation: The digits are replaced as follows:
- s[1] -> shift('a',1) = 'b'
- s[3] -> shift('c',1) = 'd'
- s[5] -> shift('e',1) = 'f'
```

**Example 2:**

```
Input: s = "a1b2c3d4e"
Output: "abbdcfdhe"
Explanation: The digits are replaced as follows:
- s[1] -> shift('a',1) = 'b'
- s[3] -> shift('b',2) = 'd'
- s[5] -> shift('c',3) = 'f'
- s[7] -> shift('d',4) = 'h'
```

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists only of lowercase English letters and digits.
- `shift(s[i-1], s[i]) <= 'z'` for all **odd** indices `i`.

## Hints

- We just need to replace every even positioned character with the character s\[i\] positions ahead of the character preceding it
- Get the position of the preceeding character in alphabet then advance it s\[i\] positions and get the character at that position

## Similar Questions

- [字母移位](https://leetcode.cn/problems/shifting-letters/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def replaceDigits(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string replaceDigits(string s) {
        
    }
};
```
