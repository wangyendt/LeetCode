---
id: "680"
slug: "valid-palindrome-ii"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","two-pointers","string"]
ac_rate: 41.74786044916089
likes: 739
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/valid-palindrome-ii/"
leetcode_com_url: "https://leetcode.com/problems/valid-palindrome-ii/"
---

# 680. 验证回文串 II / Valid Palindrome II

## 中文题目

给你一个字符串 `s`，**最多** 可以从中删除一个字符。

请你判断 `s` 是否能成为回文字符串：如果能，返回 `true` ；否则，返回 `false` 。

**示例 1：**

```
输入：s = "aba"
输出：true
```

**示例 2：**

```
输入：s = "abca"
输出：true
解释：你可以删除字符 'c' 。
```

**示例 3：**

```
输入：s = "abc"
输出：false
```

**提示：**

- `1 <= s.length <= 105`
- `s` 由小写英文字母组成

## English Statement

Given a string `s`, return `true` *if the* `s` *can be palindrome after deleting **at most one** character from it*.

**Example 1:**

```
Input: s = "aba"
Output: true
```

**Example 2:**

```
Input: s = "abca"
Output: true
Explanation: You could delete the character 'c'.
```

**Example 3:**

```
Input: s = "abc"
Output: false
```

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of lowercase English letters.

## Hints

_No hints available._

## Similar Questions

- [验证回文串](https://leetcode.cn/problems/valid-palindrome/) (Easy)
- [验证回文串 III](https://leetcode.cn/problems/valid-palindrome-iii/) (Hard)
- [验证回文串 IV](https://leetcode.cn/problems/valid-palindrome-iv/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def validPalindrome(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool validPalindrome(string s) {
        
    }
};
```
