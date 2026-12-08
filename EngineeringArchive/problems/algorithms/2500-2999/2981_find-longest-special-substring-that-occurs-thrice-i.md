---
id: "2981"
slug: "find-longest-special-substring-that-occurs-thrice-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string","binary-search","counting","sliding-window"]
ac_rate: 58.81886744215774
likes: 55
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-longest-special-substring-that-occurs-thrice-i/"
leetcode_com_url: "https://leetcode.com/problems/find-longest-special-substring-that-occurs-thrice-i/"
---

# 2981. 找出出现至少三次的最长特殊子字符串 I / Find Longest Special Substring That Occurs Thrice I

## 中文题目

给你一个仅由小写英文字母组成的字符串 `s` 。

如果一个字符串仅由单一字符组成，那么它被称为 **特殊** 字符串。例如，字符串 `"abc"` 不是特殊字符串，而字符串 `"ddd"`、`"zz"` 和 `"f"` 是特殊字符串。

返回在 `s` 中出现 **至少三次** 的 **最长特殊子字符串** 的长度，如果不存在出现至少三次的特殊子字符串，则返回 `-1` 。

**子字符串** 是字符串中的一个连续 **非空** 字符序列。

**示例 1：**

```
输入：s = "aaaa"
输出：2
解释：出现三次的最长特殊子字符串是 "aa" ：子字符串 "aaaa"、"aaaa" 和 "aaaa"。
可以证明最大长度是 2 。
```

**示例 2：**

```
输入：s = "abcdef"
输出：-1
解释：不存在出现至少三次的特殊子字符串。因此返回 -1 。
```

**示例 3：**

```
输入：s = "abcaba"
输出：1
解释：出现三次的最长特殊子字符串是 "a" ：子字符串 "abcaba"、"abcaba" 和 "abcaba"。
可以证明最大长度是 1 。
```

**提示：**

- `3 <= s.length <= 50`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` that consists of lowercase English letters.

A string is called **special** if it is made up of only a single character. For example, the string `"abc"` is not special, whereas the strings `"ddd"`, `"zz"`, and `"f"` are special.

Return *the length of the **longest special substring** of* `s` *which occurs **at least thrice***, *or* `-1` *if no special substring occurs at least thrice*.

A **substring** is a contiguous **non-empty** sequence of characters within a string.

**Example 1:**

```
Input: s = "aaaa"
Output: 2
Explanation: The longest special substring which occurs thrice is "aa": substrings "aaaa", "aaaa", and "aaaa".
It can be shown that the maximum length achievable is 2.
```

**Example 2:**

```
Input: s = "abcdef"
Output: -1
Explanation: There exists no special substring which occurs at least thrice. Hence return -1.
```

**Example 3:**

```
Input: s = "abcaba"
Output: 1
Explanation: The longest special substring which occurs thrice is "a": substrings "abcaba", "abcaba", and "abcaba".
It can be shown that the maximum length achievable is 1.
```

**Constraints:**

- `3 <= s.length <= 50`
- `s` consists of only lowercase English letters.

## Hints

- The constraints are small.
- Brute force checking all substrings.

## Similar Questions

- [无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) (Medium)
- [至少有 K 个重复字符的最长子串](https://leetcode.cn/problems/longest-substring-with-at-least-k-repeating-characters/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumLength(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumLength(string s) {
        
    }
};
```
