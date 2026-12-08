---
id: "686"
slug: "repeated-string-match"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","string-matching","knuth-morris-pratt-algorithm","boyer-moore-string-search-algorithm","z-algorithm"]
ac_rate: 39.844504388888545
likes: 365
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/repeated-string-match/"
leetcode_com_url: "https://leetcode.com/problems/repeated-string-match/"
---

# 686. 重复叠加字符串匹配 / Repeated String Match

## 中文题目

给定两个由小写英文字母组成的字符串 `a` 和 `b`。

返回重复字符串 `a` 的 **最小** 次数，使得字符串 `b` 成为它的子字符串。如果 `b` 无法成为 `a` 的子字符串，则返回 -1。

**注意：**字符串 `"abc"` 重复叠加 0 次是 `""`，重复叠加 1 次是 `"abc"`，重复叠加 2 次是 `"abcabc"`。

**子数组** 是数组中连续的元素序列。

**示例 1：**

```
输入：a = "abcd", b = "cdabcdab"
输出：3
解释：a 重复叠加三遍后为 "abcdabcdabcd", 此时 b 是其子串。
```

**示例 2：**

```
输入：a = "a", b = "aa"
输出：2
```

**示例 3：**

```
输入：a = "a", b = "a"
输出：1
```

**示例 4：**

```
输入：a = "abc", b = "wxyz"
输出：-1
```

**提示：**

- `1 <= a.length <= 104`
- `1 <= b.length <= 104`
- `a` 和 `b` 由小写英文字母组成

## English Statement

You are given two strings `a` and `b`​​​​​​​ consisting of lowercase English letters​​​​​​​.

Return the **minimum** number of times you should repeat string `a` so that string `b` is a **substring** of it. If it is **impossible** for `b`​​​​​​ to be a substring of `a` after repeating it, return -1.

**Note:** string `"abc"` repeated 0 times is `""`, repeated 1 time is `"abc"` and repeated 2 times is `"abcabc"`.

A **subarray** is a contiguous sequence of elements within an array.

**Example 1:**

```
Input: a = "abcd", b = "cdabcdab"
Output: 3
Explanation: We return 3 because by repeating a three times "abcdabcdabcd", b is a substring of it.
```

**Example 2:**

```
Input: a = "a", b = "aa"
Output: 2
```

**Constraints:**

- `1 <= a.length, b.length <= 104`
- `a` and `b` consist of lowercase English letters.

## Hints

_No hints available._

## Similar Questions

- [重复的子字符串](https://leetcode.cn/problems/repeated-substring-pattern/) (Easy)
- [重复字符串匹配 II](https://leetcode.cn/problems/repeated-string-match-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int repeatedStringMatch(string a, string b) {
        
    }
};
```
