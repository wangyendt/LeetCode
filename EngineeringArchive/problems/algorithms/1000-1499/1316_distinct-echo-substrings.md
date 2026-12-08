---
id: "1316"
slug: "distinct-echo-substrings"
difficulty: "Hard"
category: "Algorithms"
tags: ["trie","string","suffix-array","suffix-tree","hash-function","rolling-hash","suffix-automaton"]
ac_rate: 55.07770377418332
likes: 66
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/distinct-echo-substrings/"
leetcode_com_url: "https://leetcode.com/problems/distinct-echo-substrings/"
---

# 1316. 不同的循环子字符串 / Distinct Echo Substrings

## 中文题目

给你一个字符串 `text` ，请你返回满足下述条件的 **不同** 非空子字符串的数目：

- 可以写成某个字符串与其自身相连接的形式（即，可以写为 `a + a`，其中 `a` 是某个字符串）。

例如，`abcabc` 就是 `abc` 和它自身连接形成的。

**示例 1：**

```
输入：text = "abcabcabc"
输出：3
解释：3 个子字符串分别为 "abcabc"，"bcabca" 和 "cabcab" 。
```

**示例 2：**

```
输入：text = "leetcodeleetcode"
输出：2
解释：2 个子字符串为 "ee" 和 "leetcodeleetcode" 。
```

**提示：**

- `1 <= text.length <= 2000`
- `text` 只包含小写英文字母。

## English Statement

Return the number of **distinct** non-empty substrings of `text` that can be written as the concatenation of some string with itself (i.e. it can be written as `a + a` where `a` is some string).

**Example 1:**

```
Input: text = "abcabcabc"
Output: 3
Explanation: The 3 substrings are "abcabc", "bcabca" and "cabcab".
```

**Example 2:**

```
Input: text = "leetcodeleetcode"
Output: 2
Explanation: The 2 substrings are "ee" and "leetcodeleetcode".
```

**Constraints:**

- `1 <= text.length <= 2000`
- `text` has only lowercase English letters.

## Hints

- Given a substring of the text, how to check if it can be written as the concatenation of a string with itself ?
- We can do that in linear time, a faster way is to use hashing.
- Try all substrings and use hashing to check them.

## Similar Questions

- [查找给定哈希值的子串](https://leetcode.cn/problems/find-substring-with-given-hash-value/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def distinctEchoSubstrings(self, text: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int distinctEchoSubstrings(string text) {
        
    }
};
```
