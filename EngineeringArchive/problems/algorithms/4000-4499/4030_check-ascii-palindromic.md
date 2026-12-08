---
id: "4030"
slug: "check-ascii-palindromic"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","two-pointers","string"]
ac_rate: 67.94473229706391
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-ascii-palindromic/"
leetcode_com_url: "https://leetcode.com/problems/check-ascii-palindromic/"
---

# 4030. 判断 ASCII 值回文 / Check ASCII Palindromic

## 中文题目

给你一个由小写英文字母组成的字符串 `s`。

将 `s` 中的每个字符替换为其 ASCII 值对应的 8 位二进制表示，**包括前导零**，并保持字符原有顺序，从而构造一个**二进制字符串**。

如果得到的二进制字符串是一个 **回文串** ，则返回 `true`；否则返回 `false`。

**二进制字符串** 是指仅由字符 `'0'` 和 `'1'` 组成的字符串。

**回文串** 是指正着读和反着读都相同的字符串。

**示例 1：**

**输入：** s = "ff"

**输出：** true

**解释：**

- 字符 `f` 的 ASCII 值为 102，其 8 位二进制表示为 `01100110`。
- 因此，得到的二进制字符串为 `0110011001100110`。
- 由于该二进制字符串是一个 **回文串** ，因此输出为 `true`。

**示例 2：**

**输入：** s = "leet"

**输出：** false

**解释：**

- 字符 `l`、`e`、`e` 和 `t` 的 ASCII 值分别为 108、101、101 和 116 。
- 它们对应的 8 位二进制表示分别为 `01101100`、`01100101`、`01100101` 和 `01110100`。
- 因此，得到的二进制字符串为 `01101100011001010110010101110100`。
- 由于该二进制字符串不是一个 **回文串** ，因此输出为 `false`。

**提示：**

- `1 <= s.length <= 100`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` consisting of lowercase English letters.

Construct a **binary string** by replacing each character in `s` with the 8-bit binary representation of its ASCII value, **including leading zeros**, while preserving the original order of the characters.

Return `true` if the resulting binary string is a **palindrome**. Otherwise, return `false`.

**Example 1:**

**Input:** s = "ff"

**Output:** true

**Explanation:**

- The ASCII value of `f` is 102, whose 8-bit binary representation is `01100110`.
- Thus, the binary string is `0110011001100110`.
- Since this binary string is a **palindrome**, the output is `true`.

**Example 2:**

**Input:** s = "leet"

**Output:** false

**Explanation:**

- The ASCII values of `l`, `e`, `e`, and `t` are 108, 101, 101, and 116, respectively.
- Their 8-bit binary representations are `01101100`, `01100101`, `01100101`, and `01110100`.
- Thus, the binary string is `01101100011001010110010101110100`.
- Since this binary string is not a **palindrome**, the output is `false`.

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists of lowercase English letters.

## Hints

- Convert each character to its 8-bit binary representation, concatenate the representations, and check whether the resulting string equals its reverse.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isPalindromic(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isPalindromic(string s) {
        
    }
};
```
