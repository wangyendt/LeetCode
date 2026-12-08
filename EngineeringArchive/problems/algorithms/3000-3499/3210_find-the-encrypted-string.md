---
id: "3210"
slug: "find-the-encrypted-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 67.23101777059775
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-encrypted-string/"
leetcode_com_url: "https://leetcode.com/problems/find-the-encrypted-string/"
---

# 3210. 找出加密后的字符串 / Find the Encrypted String

## 中文题目

给你一个字符串 `s` 和一个整数 `k`。请你使用以下算法加密字符串：

- 对于字符串 `s` 中的每个字符 `c`，用字符串中 `c` 后面的第 `k` 个字符替换 `c`（以循环方式）。

返回加密后的字符串。

**示例 1：**

**输入：** s = "dart", k = 3

**输出：** "tdar"

**解释：**

- 对于 `i = 0`，`'d'` 后面的第 3 个字符是 `'t'`。
- 对于 `i = 1`，`'a'` 后面的第 3 个字符是 `'d'`。
- 对于 `i = 2`，`'r'` 后面的第 3 个字符是 `'a'`。
- 对于 `i = 3`，`'t'` 后面的第 3 个字符是 `'r'`。

**示例 2：**

**输入：** s = "aaa", k = 1

**输出：** "aaa"

**解释：**

由于所有字符都相同，加密后的字符串也将相同。

**提示：**

- `1 <= s.length <= 100`
- `1 <= k <= 104`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` and an integer `k`. Encrypt the string using the following algorithm:

- For each character `c` in `s`, replace `c` with the `kth` character after `c` in the string (in a cyclic manner).

Return the *encrypted string*.

**Example 1:**

**Input:** s = "dart", k = 3

**Output:** "tdar"

**Explanation:**

- For `i = 0`, the 3<sup>rd</sup> character after `'d'` is `'t'`.
- For `i = 1`, the 3<sup>rd</sup> character after `'a'` is `'d'`.
- For `i = 2`, the 3<sup>rd</sup> character after `'r'` is `'a'`.
- For `i = 3`, the 3<sup>rd</sup> character after `'t'` is `'r'`.

**Example 2:**

**Input:** s = "aaa", k = 1

**Output:** "aaa"

**Explanation:**

As all the characters are the same, the encrypted string will also be the same.

**Constraints:**

- `1 <= s.length <= 100`
- `1 <= k <= 104`
- `s` consists only of lowercase English letters.

## Hints

- Make a new string such that for each character in `s`, character `i` will correspond to `(i + k) % s.length` character in the original string.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def getEncryptedString(self, s: str, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string getEncryptedString(string s, int k) {
        
    }
};
```
