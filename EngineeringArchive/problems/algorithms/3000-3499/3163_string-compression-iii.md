---
id: "3163"
slug: "string-compression-iii"
difficulty: "Medium"
category: "Algorithms"
tags: ["string"]
ac_rate: 63.14572089437163
likes: 13
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/string-compression-iii/"
leetcode_com_url: "https://leetcode.com/problems/string-compression-iii/"
---

# 3163. 压缩字符串 III / String Compression III

## 中文题目

给你一个字符串 `word`，请你使用以下算法进行压缩：

- 从空字符串 `comp` 开始。当 `word` **不为空** 时，执行以下操作：

  - 移除 `word` 的最长单字符前缀，该前缀由单一字符 `c` 重复多次组成，且该前缀长度 **最多** 为 9 。
  - 将前缀的长度和字符 `c` 追加到 `comp` 。

返回字符串 `comp` 。

**示例 1：**

**输入：**word = "abcde"

**输出：**"1a1b1c1d1e"

**解释：**

初始时，`comp = ""` 。进行 5 次操作，每次操作分别选择 `"a"`、`"b"`、`"c"`、`"d"` 和 `"e"` 作为前缀。

对每个前缀，将 `"1"` 和对应的字符追加到 `comp`。

**示例 2：**

**输入：**word = "aaaaaaaaaaaaaabb"

**输出：**"9a5a2b"

**解释：**

初始时，`comp = ""`。进行 3 次操作，每次操作分别选择 `"aaaaaaaaa"`、`"aaaaa"` 和 `"bb"` 作为前缀。

- 对于前缀 `"aaaaaaaaa"`，将 `"9"` 和 `"a"` 追加到 `comp`。
- 对于前缀 `"aaaaa"`，将 `"5"` 和 `"a"` 追加到 `comp`。
- 对于前缀 `"bb"`，将 `"2"` 和 `"b"` 追加到 `comp`。

**提示：**

- `1 <= word.length <= 2 * 105`
- `word` 仅由小写英文字母组成。

## English Statement

Given a string `word`, compress it using the following algorithm:

- Begin with an empty string `comp`. While `word` is **not** empty, use the following operation:

  - Remove a maximum length prefix of `word` made of a *single character* `c` repeating **at most** 9 times.
  - Append the length of the prefix followed by `c` to `comp`.

Return the string `comp`.

**Example 1:**

**Input:** word = "abcde"

**Output:** "1a1b1c1d1e"

**Explanation:**

Initially, `comp = ""`. Apply the operation 5 times, choosing `"a"`, `"b"`, `"c"`, `"d"`, and `"e"` as the prefix in each operation.

For each prefix, append `"1"` followed by the character to `comp`.

**Example 2:**

**Input:** word = "aaaaaaaaaaaaaabb"

**Output:** "9a5a2b"

**Explanation:**

Initially, `comp = ""`. Apply the operation 3 times, choosing `"aaaaaaaaa"`, `"aaaaa"`, and `"bb"` as the prefix in each operation.

- For prefix `"aaaaaaaaa"`, append `"9"` followed by `"a"` to `comp`.
- For prefix `"aaaaa"`, append `"5"` followed by `"a"` to `comp`.
- For prefix `"bb"`, append `"2"` followed by `"b"` to `comp`.

**Constraints:**

- `1 <= word.length <= 2 * 105`
- `word` consists only of lowercase English letters.

## Hints

- Each time, just cut the same character in prefix up to at max 9 times. It’s always better to cut a bigger prefix.

## Similar Questions

- [压缩字符串](https://leetcode.cn/problems/string-compression/) (Medium)
- [压缩字符串 II](https://leetcode.cn/problems/string-compression-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def compressedString(self, word: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string compressedString(string word) {
        
    }
};
```
