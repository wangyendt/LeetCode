---
id: "4131"
slug: "decrypt-the-message"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 68.78001921229587
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/decrypt-the-message/"
leetcode_com_url: "https://leetcode.com/problems/decrypt-the-message/"
---

# 4131. 解密消息 / Decrypt the Message

## 中文题目

给你一个字符串 `s`，表示一条由一个或多个标记（token）组成的加密消息。

每个标记均由小写英文字母组成，后面紧跟一个 `'#'` 和一个表示其加密密钥的整数。标记之间用单个空格分隔。

要 **解密** 一个标记，将每个字母向 **前** 移动其密钥所指定的位数。字母表是循环的，因此将 `'a'` 向前移动一位会得到 `'z'`。

返回 **解密后的消息** ，其中密钥已被移除，解密后的单词保持原有顺序，并用单个空格分隔。

**示例 1:**

**输入:** s = "abc#1"

**输出:** "zab"

**解释:**

- 标记 `"abc#1"` 的密钥为 1，因此每个字母都向前移动一位。
- 字母 `'a'` 循环到 `'z'`，而 `'b'` 和 `'c'` 分别变成 `'a'` 和 `'b'`。
- 因此，解密后的消息是 `"zab"`。

**示例 2:**

**输入:** s = "az#2 bcd#27"

**输出:** "yx abc"

**解释:**

- 标记 `"az#2"` 的密钥为 2，因此其字母向前移动两位，变成 `"yx"`。
- 标记 `"bcd#27"` 的密钥为 27，这等同于向前移动一位。其字母变成 `"abc"`。
- 因此，解密后的消息是 `"yx abc"`。

**提示:**

- `1 <= s.length <= 105`
- `s` 由小写英文字母、`'#'`、数字和空格组成。
- 标记之间恰好由一个空格分隔，且不含前导或尾随空格。
- 每个标记包含一个或多个小写英文字母，后面紧跟 `'#'` 以及一个在 `[1, 109]` 范围内的整数（不含前导零）。

## English Statement

You are given a string `s` representing an encrypted message consisting of one or more tokens.

Each token consists of lowercase English letters, followed by `'#'` and an integer representing its encryption key. The tokens are separated by single spaces.

To **decrypt** a token, shift each letter **backward** by the number of positions specified by its key. The alphabet wraps around, so shifting `'a'` backward by one position produces `'z'`.

Return the **decrypted message**, with the keys removed and the decrypted words in their original order, separated by single spaces.

**Example 1:**

**Input:** s = "abc#1"

**Output:** "zab"

**Explanation:**

- The token `"abc#1"` has a key of 1, so each letter is shifted backward by one position.
- The letter `'a'` wraps around to `'z'`, while `'b'` and `'c'` become `'a'` and `'b'`, respectively.
- Thus, the decrypted message is `"zab"`.

**Example 2:**

**Input:** s = "az#2 bcd#27"

**Output:** "yx abc"

**Explanation:**

- The token `"az#2"` has a key of 2, so its letters are shifted backward by two positions, becoming `"yx"`.
- The token `"bcd#27"` has a key of 27, which is equivalent to shifting backward by one position. Its letters become `"abc"`.
- Thus, the decrypted message is `"yx abc"`.

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of lowercase English letters, `'#'`, digits, and spaces.
- Tokens are separated by exactly one space, with no leading or trailing spaces.
- Each token contains one or more lowercase English letters, followed by `'#'` and an integer in the range `[1, 109]` without leading zeros.

## Hints

- Split the message into tokens, then separate each token into its word and encryption key.
- Shifting by 26 positions leaves a letter unchanged, so reduce each key modulo 26.
- Represent letters by integers from 0 to 25 and apply a backward circular shift. Join the decrypted words with single spaces.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def decryptMessage(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string decryptMessage(string s) {
        
    }
};
```
