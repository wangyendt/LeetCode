---
id: "1400"
slug: "construct-k-palindrome-strings"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","hash-table","string","counting"]
ac_rate: 62.184372417592506
likes: 65
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/construct-k-palindrome-strings/"
leetcode_com_url: "https://leetcode.com/problems/construct-k-palindrome-strings/"
---

# 1400. 构造 K 个回文字符串 / Construct K Palindrome Strings

## 中文题目

给你一个字符串 `s` 和一个整数 `k` 。请你用 `s` 字符串中 **所有字符** 构造 `k` 个**非空** 回文串 。

如果你可以用 `s` 中所有字符构造 `k` 个回文字符串，那么请你返回 **True** ，否则返回 **False** 。

**示例 1：**

```
输入：s = "annabelle", k = 2
输出：true
解释：可以用 s 中所有字符构造 2 个回文字符串。
一些可行的构造方案包括："anna" + "elble"，"anbna" + "elle"，"anellena" + "b"
```

**示例 2：**

```
输入：s = "leetcode", k = 3
输出：false
解释：无法用 s 中所有字符构造 3 个回文串。
```

**示例 3：**

```
输入：s = "true", k = 4
输出：true
解释：唯一可行的方案是让 s 中每个字符单独构成一个字符串。
```

**提示：**

- `1 <= s.length <= 105`
- `s` 中所有字符都是小写英文字母。
- `1 <= k <= 105`

## English Statement

Given a string `s` and an integer `k`, return `true` if you can use all the characters in `s` to construct **non-empty** `k` palindrome strings or `false` otherwise.

**Example 1:**

```
Input: s = "annabelle", k = 2
Output: true
Explanation: You can construct two palindromes using all characters in s.
Some possible constructions "anna" + "elble", "anbna" + "elle", "anellena" + "b"
```

**Example 2:**

```
Input: s = "leetcode", k = 3
Output: false
Explanation: It is impossible to construct 3 palindromes using all the characters of s.
```

**Example 3:**

```
Input: s = "true", k = 4
Output: true
Explanation: The only possible solution is to put each character in a separate string.
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of lowercase English letters.
- `1 <= k <= 105`

## Hints

- If the s.length < k we cannot construct k strings from s and answer is false.
- If the number of characters that have odd counts is > k then the minimum number of palindrome strings we can construct is > k and answer is false.
- Otherwise you can construct exactly k palindrome strings and answer is true (why ?).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canConstruct(string s, int k) {
        
    }
};
```
