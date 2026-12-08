---
id: "3563"
slug: "lexicographically-smallest-string-after-adjacent-removals"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 35.37668289888284
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/lexicographically-smallest-string-after-adjacent-removals/"
leetcode_com_url: "https://leetcode.com/problems/lexicographically-smallest-string-after-adjacent-removals/"
---

# 3563. 移除相邻字符后字典序最小的字符串 / Lexicographically Smallest String After Adjacent Removals

## 中文题目

给你一个由小写英文字母组成的字符串 `s`。

你可以进行以下操作任意次（包括零次）：

- 移除字符串中 **任意** 一对 **相邻** 字符，这两个字符在字母表中是 **连续** 的，无论顺序如何（例如，`'a'` 和 `'b'`，或者 `'b'` 和 `'a'`）。
- 将剩余字符左移以填补空隙。

返回经过最优操作后可以获得的 **字典序最小** 的字符串。

当且仅当在第一个不同的位置上，字符串 `a` 的字母在字母表中出现的位置早于字符串 `b` 的字母，则认为字符串 `a` 的 **字典序小于** 字符串 `b`，。  
 如果 `min(a.length, b.length)` 个字符都相同，则较短的字符串字典序更小。

**注意：**字母表被视为循环的，因此 `'a'` 和 `'z'` 也视为连续。

**示例 1：**

**输入：** s = "abc"

**输出：** "a"

**解释：**

- 从字符串中移除 `"bc"`，剩下 `"a"`。
- 无法进行更多操作。因此，经过所有可能的移除后，字典序最小的字符串是 `"a"`。

**示例 2：**

**输入：** s = "bcda"

**输出：** ""

**解释：**

- 从字符串中移除 `"cd"`，剩下 `"ba"`。
- 从字符串中移除 `"ba"`，剩下 `""`。
- 无法进行更多操作。因此，经过所有可能的移除后，字典序最小的字符串是 `""`。

**示例 3：**

**输入：** s = "zdce"

**输出：** "zdce"

**解释：**

- 从字符串中移除 `"dc"`，剩下 `"ze"`。
- 无法对 `"ze"` 进行更多操作。
- 然而，由于 `"zdce"` 的字典序小于 `"ze"`。因此，经过所有可能的移除后，字典序最小的字符串是 `"zdce"`。

**提示：**

- `1 <= s.length <= 250`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` consisting of lowercase English letters.

You can perform the following operation any number of times (including zero):

- Remove **any** pair of **adjacent** characters in the string that are **consecutive** in the alphabet, in either order (e.g., `'a'` and `'b'`, or `'b'` and `'a'`).
- Shift the remaining characters to the left to fill the gap.

Return the **lexicographically smallest** string that can be obtained after performing the operations optimally.

**Note:** Consider the alphabet as circular, thus `'a'` and `'z'` are consecutive.

**Example 1:**

**Input:** s = "abc"

**Output:** "a"

**Explanation:**

- Remove `"bc"` from the string, leaving `"a"` as the remaining string.
- No further operations are possible. Thus, the lexicographically smallest string after all possible removals is `"a"`.

**Example 2:**

**Input:** s = "bcda"

**Output:** ""

**Explanation:**

- **​​​​​​​**Remove `"cd"` from the string, leaving `"ba"` as the remaining string.
- Remove `"ba"` from the string, leaving `""` as the remaining string.
- No further operations are possible. Thus, the lexicographically smallest string after all possible removals is `""`.

**Example 3:**

**Input:** s = "zdce"

**Output:** "zdce"

**Explanation:**

- Remove `"dc"` from the string, leaving `"ze"` as the remaining string.
- No further operations are possible on `"ze"`.
- However, since `"zdce"` is lexicographically smaller than `"ze"`, the smallest string after all possible removals is `"zdce"`.

**Constraints:**

- `1 <= s.length <= 250`
- `s` consists only of lowercase English letters.

## Hints

- As a result of the operation, some of the substrings can be removed
- Find out using DP, which substrings can we remove
- Now, try to build the ans using this DP
- Define ans\[i\] = lex smallest string that can be made in \[i, n - 1\], then ans\[i\] = lex\_smallest of { choose one char s\[j\] in \[i, n - 1\] + ans\[j + 1\] }

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def lexicographicallySmallestString(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string lexicographicallySmallestString(string s) {
        
    }
};
```
