---
id: "1745"
slug: "palindrome-partitioning-iv"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 59.83506633201864
likes: 92
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/palindrome-partitioning-iv/"
leetcode_com_url: "https://leetcode.com/problems/palindrome-partitioning-iv/"
---

# 1745. 分割回文串 IV / Palindrome Partitioning IV

## 中文题目

给你一个字符串 `s` ，如果可以将它分割成三个 **非空** 回文子字符串，那么返回 `true` ，否则返回 `false` 。

当一个字符串正着读和反着读是一模一样的，就称其为 **回文字符串** 。

**示例 1：**

```
输入：s = "abcbdd"
输出：true
解释："abcbdd" = "a" + "bcb" + "dd"，三个子字符串都是回文的。
```

**示例 2：**

```
输入：s = "bcbddxy"
输出：false
解释：s 没办法被分割成 3 个回文子字符串。
```

**提示：**

- `3 <= s.length <= 2000`
- `s`​​​​​​ 只包含小写英文字母。

## English Statement

Given a string `s`, return `true` *if it is possible to split the string* `s` *into three **non-empty** palindromic substrings. Otherwise, return* `false`.​​​​​

A string is said to be palindrome if it the same string when reversed.

**Example 1:**

```
Input: s = "abcbdd"
Output: true
Explanation: "abcbdd" = "a" + "bcb" + "dd", and all three substrings are palindromes.
```

**Example 2:**

```
Input: s = "bcbddxy"
Output: false
Explanation: s cannot be split into 3 palindromes.
```

**Constraints:**

- `3 <= s.length <= 2000`
- `s`​​​​​​ consists only of lowercase English letters.

## Hints

- Preprocess checking palindromes in O(1)
- Note that one string is a prefix and another one is a suffix you can try brute forcing the rest

## Similar Questions

- [分割回文串](https://leetcode.cn/problems/palindrome-partitioning/) (Medium)
- [分割回文串 II](https://leetcode.cn/problems/palindrome-partitioning-ii/) (Hard)
- [分割回文串 III](https://leetcode.cn/problems/palindrome-partitioning-iii/) (Hard)
- [不重叠回文子字符串的最大数目](https://leetcode.cn/problems/maximum-number-of-non-overlapping-palindrome-substrings/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def checkPartitioning(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkPartitioning(string s) {
        
    }
};
```
