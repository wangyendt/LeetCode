---
id: "3271"
slug: "hash-divided-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","simulation"]
ac_rate: 83.35708630245448
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/hash-divided-string/"
leetcode_com_url: "https://leetcode.com/problems/hash-divided-string/"
---

# 3271. 哈希分割字符串 / Hash Divided String

## 中文题目

给你一个长度为 `n` 的字符串 `s` 和一个整数 `k` ，`n` 是 `k` 的 **倍数** 。你的任务是将字符串 `s` 哈希为一个长度为 `n / k` 的新字符串 `result` 。

首先，将 `s` 分割成 `n / k` 个 **子字符串** ，每个子字符串的长度都为 `k` 。然后，将 `result` 初始化为一个 **空** 字符串。

我们依次从前往后处理每一个 **子字符串** ：

- 一个字符的 **哈希值** 是它在 **字母表** 中的下标（也就是 `'a' → 0` ，`'b' → 1` ，... ，`'z' → 25`）。
- 将子字符串中字母的 **哈希值** 求和。
- 将和对 26 取余，将结果记为 `hashedChar` 。
- 找到小写字母表中 `hashedChar` 对应的字符。
- 将该字符添加到 `result` 的末尾。

返回 `result` 。

**示例 1：**

**输入：**s = "abcd", k = 2

**输出：**"bf"

**解释：**

第一个字符串为 `"ab"` ，`0 + 1 = 1` ，`1 % 26 = 1` ，`result[0] = 'b'` 。

第二个字符串为： `"cd"` ，`2 + 3 = 5` ，`5 % 26 = 5` ，`result[1] = 'f'` 。

**示例 2：**

**输入：**s = "mxz", k = 3

**输出：**"i"

**解释：**

唯一的子字符串为 `"mxz"` ，`12 + 23 + 25 = 60` ，`60 % 26 = 8` ，`result[0] = 'i'` 。

**提示：**

- `1 <= k <= 100`
- `k <= s.length <= 1000`
- `s.length` 能被 `k` 整除。
- `s` 只含有小写英文字母。

## English Statement

You are given a string `s` of length `n` and an integer `k`, where `n` is a **multiple** of `k`. Your task is to hash the string `s` into a new string called `result`, which has a length of `n / k`.

First, divide `s` into `n / k` **substrings**, each with a length of `k`. Then, initialize `result` as an **empty** string.

For each **substring** in order from the beginning:

- The **hash value** of a character is the index of that character in the **English alphabet** (e.g., `'a' → 0`, `'b' → 1`, ..., `'z' → 25`).
- Calculate the *sum* of all the **hash values** of the characters in the substring.
- Find the remainder of this sum when divided by 26, which is called `hashedChar`.
- Identify the character in the English lowercase alphabet that corresponds to `hashedChar`.
- Append that character to the end of `result`.

Return `result`.

**Example 1:**

**Input:** s = "abcd", k = 2

**Output:** "bf"

**Explanation:**

First substring: `"ab"`, `0 + 1 = 1`, `1 % 26 = 1`, `result[0] = 'b'`.

Second substring: `"cd"`, `2 + 3 = 5`, `5 % 26 = 5`, `result[1] = 'f'`.

**Example 2:**

**Input:** s = "mxz", k = 3

**Output:** "i"

**Explanation:**

The only substring: `"mxz"`, `12 + 23 + 25 = 60`, `60 % 26 = 8`, `result[0] = 'i'`.

**Constraints:**

- `1 <= k <= 100`
- `k <= s.length <= 1000`
- `s.length` is divisible by `k`.
- `s` consists only of lowercase English letters.

## Hints

- Try to find each substring.
- Use a for loop to find `hashedChar` of each substring.
- Find the answer using `hashedChar` of each substring.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def stringHash(self, s: str, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string stringHash(string s, int k) {
        
    }
};
```
