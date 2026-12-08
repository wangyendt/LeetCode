---
id: "1876"
slug: "substrings-of-size-three-with-distinct-characters"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string","counting","sliding-window"]
ac_rate: 70.3064111461058
likes: 38
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/substrings-of-size-three-with-distinct-characters/"
leetcode_com_url: "https://leetcode.com/problems/substrings-of-size-three-with-distinct-characters/"
---

# 1876. 长度为三且各字符不同的子字符串 / Substrings of Size Three with Distinct Characters

## 中文题目

如果一个字符串不含有任何重复字符，我们称这个字符串为 **好** 字符串。

给你一个字符串 `s` ，请你返回 `s` 中长度为 **3** 的 **好子字符串** 的数量。

注意，如果相同的好子字符串出现多次，每一次都应该被记入答案之中。

**子字符串** 是一个字符串中连续的字符序列。

**示例 1：**

```
输入：s = "xyzzaz"
输出：1
解释：总共有 4 个长度为 3 的子字符串："xyz"，"yzz"，"zza" 和 "zaz" 。
唯一的长度为 3 的好子字符串是 "xyz" 。
```

**示例 2：**

```
输入：s = "aababcabc"
输出：4
解释：总共有 7 个长度为 3 的子字符串："aab"，"aba"，"bab"，"abc"，"bca"，"cab" 和 "abc" 。
好子字符串包括 "abc"，"bca"，"cab" 和 "abc" 。
```

**提示：**

- `1 <= s.length <= 100`
- `s`​​​​​​ 只包含小写英文字母。

## English Statement

A string is **good** if there are no repeated characters.

Given a string `s`​​​​​, return *the number of **good substrings** of length **three** in* `s`​​​​​​.

Note that if there are multiple occurrences of the same substring, every occurrence should be counted.

A **substring** is a contiguous sequence of characters in a string.

**Example 1:**

```
Input: s = "xyzzaz"
Output: 1
Explanation: There are 4 substrings of size 3: "xyz", "yzz", "zza", and "zaz". 
The only good substring of length 3 is "xyz".
```

**Example 2:**

```
Input: s = "aababcabc"
Output: 4
Explanation: There are 7 substrings of size 3: "aab", "aba", "bab", "abc", "bca", "cab", and "abc".
The good substrings are "abc", "bca", "cab", and "abc".
```

**Constraints:**

- `1 <= s.length <= 100`
- `s`​​​​​​ consists of lowercase English letters.

## Hints

- Try using a set to find out the number of distinct characters in a substring.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countGoodSubstrings(string s) {
        
    }
};
```
