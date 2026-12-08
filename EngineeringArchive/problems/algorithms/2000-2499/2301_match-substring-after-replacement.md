---
id: "2301"
slug: "match-substring-after-replacement"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","string","string-matching"]
ac_rate: 47.23027241864701
likes: 22
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/match-substring-after-replacement/"
leetcode_com_url: "https://leetcode.com/problems/match-substring-after-replacement/"
---

# 2301. 替换字符后匹配 / Match Substring After Replacement

## 中文题目

给你两个字符串 `s` 和 `sub` 。同时给你一个二维字符数组 `mappings` ，其中 `mappings[i] = [oldi, newi]` 表示你可以将 `sub` 中任意数目的 `oldi` 字符替换为 `newi` 。`sub` 中每个字符 **不能** 被替换超过一次。

如果使用 `mappings` 替换 0 个或者若干个字符，可以将 `sub` 变成 `s` 的一个子字符串，请你返回 `true`，否则返回 `false` 。

一个 **子字符串** 是字符串中连续非空的字符序列。

**示例 1：**

```
输入：s = "fool3e7bar", sub = "leet", mappings = [["e","3"],["t","7"],["t","8"]]
输出：true
解释：将 sub 中第一个 'e' 用 '3' 替换，将 't' 用 '7' 替换。
现在 sub = "l3e7" ，它是 s 的子字符串，所以我们返回 true 。
```

**示例 2：**

```
输入：s = "fooleetbar", sub = "f00l", mappings = [["o","0"]]
输出：false
解释：字符串 "f00l" 不是 s 的子串且没有可以进行的修改。
注意我们不能用 'o' 替换 '0' 。
```

**示例 3：**

```
输入：s = "Fool33tbaR", sub = "leetd", mappings = [["e","3"],["t","7"],["t","8"],["d","b"],["p","b"]]
输出：true
解释：将 sub 里第一个和第二个 'e' 用 '3' 替换，用 'b' 替换 sub 里的 'd' 。
得到 sub = "l33tb" ，它是 s 的子字符串，所以我们返回 true 。
```

**提示：**

- `1 <= sub.length <= s.length <= 5000`
- `0 <= mappings.length <= 1000`
- `mappings[i].length == 2`
- `oldi != newi`
- `s` 和 `sub` 只包含大写和小写英文字母和数字。
- `oldi` 和 `newi` 是大写、小写字母或者是个数字。

## English Statement

You are given two strings `s` and `sub`. You are also given a 2D character array `mappings` where `mappings[i] = [oldi, newi]` indicates that you may perform the following operation **any** number of times:

- **Replace** a character `oldi` of `sub` with `newi`.

Each character in `sub` **cannot** be replaced more than once.

Return `true` *if it is possible to make* `sub` *a substring of* `s` *by replacing zero or more characters according to* `mappings`. Otherwise, return `false`.

A **substring** is a contiguous non-empty sequence of characters within a string.

**Example 1:**

```
Input: s = "fool3e7bar", sub = "leet", mappings = [["e","3"],["t","7"],["t","8"]]
Output: true
Explanation: Replace the first 'e' in sub with '3' and 't' in sub with '7'.
Now sub = "l3e7" is a substring of s, so we return true.
```

**Example 2:**

```
Input: s = "fooleetbar", sub = "f00l", mappings = [["o","0"]]
Output: false
Explanation: The string "f00l" is not a substring of s and no replacements can be made.
Note that we cannot replace '0' with 'o'.
```

**Example 3:**

```
Input: s = "Fool33tbaR", sub = "leetd", mappings = [["e","3"],["t","7"],["t","8"],["d","b"],["p","b"]]
Output: true
Explanation: Replace the first and second 'e' in sub with '3' and 'd' in sub with 'b'.
Now sub = "l33tb" is a substring of s, so we return true.

```

**Constraints:**

- `1 <= sub.length <= s.length <= 5000`
- `0 <= mappings.length <= 1000`
- `mappings[i].length == 2`
- `oldi != newi`
- `s` and `sub` consist of uppercase and lowercase English letters and digits.
- `oldi` and `newi` are either uppercase or lowercase English letters or digits.

## Hints

- Enumerate all substrings of s with the same length as sub, and compare each substring to sub for equality.
- How can you quickly tell if a character of s can result from replacing the corresponding character in sub?

## Similar Questions

- [添加与搜索单词 - 数据结构设计](https://leetcode.cn/problems/design-add-and-search-words-data-structure/) (Medium)
- [匹配模式数组的子数组数目 II](https://leetcode.cn/problems/number-of-subarrays-that-match-a-pattern-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool matchReplacement(string s, string sub, vector<vector<char>>& mappings) {
        
    }
};
```
