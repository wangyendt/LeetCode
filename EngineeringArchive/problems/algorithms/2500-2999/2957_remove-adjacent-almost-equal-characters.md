---
id: "2957"
slug: "remove-adjacent-almost-equal-characters"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string","dynamic-programming"]
ac_rate: 62.09424083769633
likes: 20
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/remove-adjacent-almost-equal-characters/"
leetcode_com_url: "https://leetcode.com/problems/remove-adjacent-almost-equal-characters/"
---

# 2957. 消除相邻近似相等字符 / Remove Adjacent Almost-Equal Characters

## 中文题目

给你一个下标从 **0** 开始的字符串 `word` 。

一次操作中，你可以选择 `word` 中任意一个下标 `i` ，将 `word[i]` 修改成任意一个小写英文字母。

请你返回消除 `word` 中所有相邻 **近似相等** 字符的 **最少** 操作次数。

两个字符 `a` 和 `b` 如果满足 `a == b` 或者 `a` 和 `b` 在字母表中是相邻的，那么我们称它们是 **近似相等** 字符。

**示例 1：**

```
输入：word = "aaaaa"
输出：2
解释：我们将 word 变为 "acaca" ，该字符串没有相邻近似相等字符。
消除 word 中所有相邻近似相等字符最少需要 2 次操作。
```

**示例 2：**

```
输入：word = "abddez"
输出：2
解释：我们将 word 变为 "ybdoez" ，该字符串没有相邻近似相等字符。
消除 word 中所有相邻近似相等字符最少需要 2 次操作。
```

**示例 3：**

```
输入：word = "zyxyxyz"
输出：3
解释：我们将 word 变为 "zaxaxaz" ，该字符串没有相邻近似相等字符。
消除 word 中所有相邻近似相等字符最少需要 3 次操作
```

**提示：**

- `1 <= word.length <= 100`
- `word` 只包含小写英文字母。

## English Statement

You are given a **0-indexed** string `word`.

In one operation, you can pick any index `i` of `word` and change `word[i]` to any lowercase English letter.

Return *the **minimum** number of operations needed to remove all adjacent **almost-equal** characters from* `word`.

Two characters `a` and `b` are **almost-equal** if `a == b` or `a` and `b` are adjacent in the alphabet.

**Example 1:**

```
Input: word = "aaaaa"
Output: 2
Explanation: We can change word into "acaca" which does not have any adjacent almost-equal characters.
It can be shown that the minimum number of operations needed to remove all adjacent almost-equal characters from word is 2.
```

**Example 2:**

```
Input: word = "abddez"
Output: 2
Explanation: We can change word into "ybdoez" which does not have any adjacent almost-equal characters.
It can be shown that the minimum number of operations needed to remove all adjacent almost-equal characters from word is 2.
```

**Example 3:**

```
Input: word = "zyxyxyz"
Output: 3
Explanation: We can change word into "zaxaxaz" which does not have any adjacent almost-equal characters. 
It can be shown that the minimum number of operations needed to remove all adjacent almost-equal characters from word is 3.
```

**Constraints:**

- `1 <= word.length <= 100`
- `word` consists only of lowercase English letters.

## Hints

- For `i > 0`, if `word[i]` and `word[i - 1]` are adjacent, we will change `word[i]` to another character. Which character should we change it to?
- We will change `word[i]` to some character that is not adjacent to `word[i - 1]` nor `word[i + 1]` (if it exists). Such a character always exists. However, since the problem does not ask for the final state of the string, It is enough to prove that the character exists and we do not need to find it.

## Similar Questions

- [生成交替二进制字符串的最少操作数](https://leetcode.cn/problems/minimum-changes-to-make-alternating-binary-string/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def removeAlmostEqualCharacters(self, word: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int removeAlmostEqualCharacters(string word) {
        
    }
};
```
