---
id: "2800"
slug: "shortest-string-that-contains-three-strings"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string","enumeration"]
ac_rate: 37.29920882282426
likes: 25
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/shortest-string-that-contains-three-strings/"
leetcode_com_url: "https://leetcode.com/problems/shortest-string-that-contains-three-strings/"
---

# 2800. 包含三个字符串的最短字符串 / Shortest String That Contains Three Strings

## 中文题目

给你三个字符串 `a` ，`b` 和 `c` ， 你的任务是找到长度 **最短** 的字符串，且这三个字符串都是它的 **子字符串** 。

如果有多个这样的字符串，请你返回 **字典序最小** 的一个。

请你返回满足题目要求的字符串。

**注意：**

- 两个长度相同的字符串 `a` 和 `b` ，如果在第一个不相同的字符处，`a` 的字母在字母表中比 `b` 的字母 **靠前** ，那么字符串 `a` 比字符串 `b` **字典序小** 。
- **子字符串** 是一个字符串中一段连续的字符序列。

**示例 1：**

```
输入：a = "abc", b = "bca", c = "aaa"
输出："aaabca"
解释：字符串 "aaabca" 包含所有三个字符串：a = ans[2...4] ，b = ans[3..5] ，c = ans[0..2] 。结果字符串的长度至少为 6 ，且"aaabca" 是字典序最小的一个。
```

**示例 2：**

```
输入：a = "ab", b = "ba", c = "aba"
输出："aba"
解释：字符串 "aba" 包含所有三个字符串：a = ans[0..1] ，b = ans[1..2] ，c = ans[0..2] 。由于 c 的长度为 3 ，结果字符串的长度至少为 3 。"aba" 是字典序最小的一个。
```

**提示：**

- `1 <= a.length, b.length, c.length <= 100`
- `a` ，`b` ，`c` 只包含小写英文字母。

## English Statement

Given three strings `a`, `b`, and `c`, your task is to find a string that has the **minimum** length and contains all three strings as **substrings**.

If there are multiple such strings, return the **lexicographically smallest** one.

Return *a string denoting the answer to the problem.*

**Notes**

- A string `a` is **lexicographically smaller** than a string `b` (of the same length) if in the first position where `a` and `b` differ, string `a` has a letter that appears **earlier** in the alphabet than the corresponding letter in `b`.
- A **substring** is a contiguous sequence of characters within a string.

**Example 1:**

```
Input: a = "abc", b = "bca", c = "aaa"
Output: "aaabca"
Explanation:  We show that "aaabca" contains all the given strings: a = ans[2...4], b = ans[3..5], c = ans[0..2]. It can be shown that the length of the resulting string would be at least 6 and "aaabca" is the lexicographically smallest one.
```

**Example 2:**

```
Input: a = "ab", b = "ba", c = "aba"
Output: "aba"
Explanation: We show that the string "aba" contains all the given strings: a = ans[0..1], b = ans[1..2], c = ans[0..2]. Since the length of c is 3, the length of the resulting string would be at least 3. It can be shown that "aba" is the lexicographically smallest one.
```

**Constraints:**

- `1 <= a.length, b.length, c.length <= 100`
- `a`, `b`, `c` consist only of lowercase English letters.

## Hints

- Think about how you can generate all possible strings that contain all three input strings as substrings. Can you come up with an efficient algorithm to do this?
- Check all permutations of the words a, b, and c. For each permutation, begin by appending some letters to the end of the first word to form the second word. Then, proceed to add more letters to generate the third word.

## Similar Questions

- [最短公共超序列](https://leetcode.cn/problems/shortest-common-supersequence/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minimumString(self, a: str, b: str, c: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string minimumString(string a, string b, string c) {
        
    }
};
```
