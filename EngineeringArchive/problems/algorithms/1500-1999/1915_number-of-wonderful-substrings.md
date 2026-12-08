---
id: "1915"
slug: "number-of-wonderful-substrings"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","hash-table","string","prefix-sum"]
ac_rate: 51.94177968905061
likes: 116
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-wonderful-substrings/"
leetcode_com_url: "https://leetcode.com/problems/number-of-wonderful-substrings/"
---

# 1915. 最美子字符串的数目 / Number of Wonderful Substrings

## 中文题目

如果某个字符串中 **至多一个** 字母出现 **奇数** 次，则称其为 **最美** 字符串。

- 例如，`"ccjjc"` 和 `"abab"` 都是最美字符串，但 `"ab"` 不是。

给你一个字符串 `word` ，该字符串由前十个小写英文字母组成（`'a'` 到 `'j'`）。请你返回 `word` 中 **最美非空子字符串** 的数目*。*如果同样的子字符串在 `word` 中出现多次，那么应当对 **每次出现** 分别计数*。*

**子字符串** 是字符串中的一个连续字符序列。

**示例 1：**

```
输入：word = "aba"
输出：4
解释：4 个最美子字符串如下所示：
- "aba" -> "a"
- "aba" -> "b"
- "aba" -> "a"
- "aba" -> "aba"
```

**示例 2：**

```
输入：word = "aabb"
输出：9
解释：9 个最美子字符串如下所示：
- "aabb" -> "a"
- "aabb" -> "aa"
- "aabb" -> "aab"
- "aabb" -> "aabb"
- "aabb" -> "a"
- "aabb" -> "abb"
- "aabb" -> "b"
- "aabb" -> "bb"
- "aabb" -> "b"
```

**示例 3：**

```
输入：word = "he"
输出：2
解释：2 个最美子字符串如下所示：
- "he" -> "h"
- "he" -> "e"
```

**提示：**

- `1 <= word.length <= 105`
- `word` 由从 `'a'` 到 `'j'` 的小写英文字母组成

## English Statement

A **wonderful** string is a string where **at most one** letter appears an **odd** number of times.

- For example, `"ccjjc"` and `"abab"` are wonderful, but `"ab"` is not.

Given a string `word` that consists of the first ten lowercase English letters (`'a'` through `'j'`), return *the **number of wonderful non-empty substrings** in* `word`*. If the same substring appears multiple times in* `word`*, then count **each occurrence** separately.*

A **substring** is a contiguous sequence of characters in a string.

**Example 1:**

```
Input: word = "aba"
Output: 4
Explanation: The four wonderful substrings are underlined below:
- "aba" -> "a"
- "aba" -> "b"
- "aba" -> "a"
- "aba" -> "aba"
```

**Example 2:**

```
Input: word = "aabb"
Output: 9
Explanation: The nine wonderful substrings are underlined below:
- "aabb" -> "a"
- "aabb" -> "aa"
- "aabb" -> "aab"
- "aabb" -> "aabb"
- "aabb" -> "a"
- "aabb" -> "abb"
- "aabb" -> "b"
- "aabb" -> "bb"
- "aabb" -> "b"
```

**Example 3:**

```
Input: word = "he"
Output: 2
Explanation: The two wonderful substrings are underlined below:
- "he" -> "h"
- "he" -> "e"
```

**Constraints:**

- `1 <= word.length <= 105`
- `word` consists of lowercase English letters from `'a'` to `'j'`.

## Hints

- For each prefix of the string, check which characters are of even frequency and which are not and represent it by a bitmask.
- Find the other prefixes whose masks differs from the current prefix mask by at most one bit.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def wonderfulSubstrings(self, word: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long wonderfulSubstrings(string word) {
        
    }
};
```
