---
id: "4126"
slug: "count-valid-k-distance-strings"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 65.07155635062612
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-valid-k-distance-strings/"
leetcode_com_url: "https://leetcode.com/problems/count-valid-k-distance-strings/"
---

# 4126. 统计有效的 K 距离字符串数目 / Count Valid K-Distance Strings

## 中文题目

给你两个整数 `n` 和 `k`。

对于一个由小写英文字母组成、长度为 `n` 的字符串 `s`，如果对于每个满足 `0 <= i < n - k` 的下标 `i`，`s[i]` 和 `s[i + k]` 都 **不同**，则称 `s` 是 **有效** 字符串。

返回长度为 `n` 的有效字符串的 **数量** 对 `109 + 7` **取模** 的结果。

**示例 1：**

**输入：** n = 3, k = 1

**输出：** 16250

**解释：**

- 下标 0 处可以选择从 `'a'` 到 `'z'` 的任意字母，共有 26 种选择。
- 下标 1 处可以选择从 `'a'` 到 `'z'` 中除下标 0 处字符以外的任意字母，共有 25 种选择。
- 下标 2 处可以选择从 `'a'` 到 `'z'` 中除下标 1 处字符以外的任意字母，共有 25 种选择。
- 有效字符串的总数为 `26 * 25 * 25 = 16250`。

**示例 2：**

**输入：** n = 3, k = 2

**输出：** 16900

**解释：**

- 下标 0 处可以选择从 `'a'` 到 `'z'` 的任意字母，共有 26 种选择。
- 下标 1 处可以选择从 `'a'` 到 `'z'` 的任意字母，共有 26 种选择。
- 下标 2 处的字符必须与下标 0 处的字符不同，因此共有 25 种选择。
- 有效字符串的总数为 `26 * 26 * 25 = 16900`。

**提示：**

- `2 <= n <= 105`
- `1 <= k < n`

## English Statement

You are given two integers `n` and `k`.

A string `s` of length `n` consisting of lowercase English letters is **valid** if `s[i]` and `s[i + k]` are **different** for every index `0 <= i < n - k`.

Return the **number** of valid strings of length `n`, **modulo** `109 + 7`.

**Example 1:**

**Input:** n = 3, k = 1

**Output:** 16250

**Explanation:**

- At index 0, we can have 26 options, from `'a'` to `'z'`.
- At index 1, we can have 25 options, from `'a'` to `'z'` except the character at index 0.
- At index 2, we can have 25 options, from `'a'` to `'z'` except the character at index 1.
- The total number of valid strings is `26 * 25 * 25 = 16250`.

**Example 2:**

**Input:** n = 3, k = 2

**Output:** 16900

**Explanation:**

- At index 0, we can have 26 options, from `'a'` to `'z'`.
- At index 1, we can have 26 options, from `'a'` to `'z'`.
- At index 2, we can have 25 options since it must be different from the character at index 0.
- The total number of valid strings is `26 * 26 * 25 = 16900`.

**Constraints:**

- `2 <= n <= 105`
- `1 <= k < n`

## Hints

- Build the string from left to right. Which earlier character restricts the choice at index i?
- The first k characters each have 26 choices. Every remaining character has 25 choices because it must differ from the character k positions earlier.
- Compute 26^k \* 25^(n - k) modulo 10^9 + 7.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countValidStrings(int n, int k) {
        
    }
};
```
