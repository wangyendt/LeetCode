---
id: "1312"
slug: "minimum-insertion-steps-to-make-a-string-palindrome"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 71.3637019830177
likes: 309
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-insertion-steps-to-make-a-string-palindrome/"
leetcode_com_url: "https://leetcode.com/problems/minimum-insertion-steps-to-make-a-string-palindrome/"
---

# 1312. 让字符串成为回文串的最少插入次数 / Minimum Insertion Steps to Make a String Palindrome

## 中文题目

给你一个字符串 `s` ，每一次操作你都可以在字符串的任意位置插入任意字符。

请你返回让 `s` 成为回文串的 **最少操作次数** 。

「回文串」是正读和反读都相同的字符串。

**示例 1：**

```
输入：s = "zzazz"
输出：0
解释：字符串 "zzazz" 已经是回文串了，所以不需要做任何插入操作。
```

**示例 2：**

```
输入：s = "mbadm"
输出：2
解释：字符串可变为 "mbdadbm" 或者 "mdbabdm" 。
```

**示例 3：**

```
输入：s = "leetcode"
输出：5
解释：插入 5 个字符后字符串变为 "leetcodocteel" 。
```

**提示：**

- `1 <= s.length <= 500`
- `s` 中所有字符都是小写字母。

## English Statement

Given a string `s`. In one step you can insert any character at any index of the string.

Return *the minimum number of steps* to make `s` palindrome.

A **Palindrome String** is one that reads the same backward as well as forward.

**Example 1:**

```
Input: s = "zzazz"
Output: 0
Explanation: The string "zzazz" is already palindrome we do not need any insertions.
```

**Example 2:**

```
Input: s = "mbadm"
Output: 2
Explanation: String can be "mbdadbm" or "mdbabdm".
```

**Example 3:**

```
Input: s = "leetcode"
Output: 5
Explanation: Inserting 5 characters the string becomes "leetcodocteel".
```

**Constraints:**

- `1 <= s.length <= 500`
- `s` consists of lowercase English letters.

## Hints

- Is dynamic programming suitable for this problem ?
- If we know the longest palindromic sub-sequence is x and the length of the string is n then, what is the answer to this problem? It is n - x as we need n - x insertions to make the remaining characters also palindrome.

## Similar Questions

- [得到回文串的最少操作次数](https://leetcode.cn/problems/minimum-number-of-moves-to-make-palindrome/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minInsertions(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minInsertions(string s) {
        
    }
};
```
