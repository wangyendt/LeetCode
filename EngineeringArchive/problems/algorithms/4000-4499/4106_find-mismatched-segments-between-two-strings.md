---
id: "4106"
slug: "find-mismatched-segments-between-two-strings"
difficulty: "Medium"
category: "Algorithms"
tags: ["string"]
ac_rate: 79.80622131565528
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-mismatched-segments-between-two-strings/"
leetcode_com_url: "https://leetcode.com/problems/find-mismatched-segments-between-two-strings/"
---

# 4106. 找出两个字符串的不匹配片段 / Find Mismatched Segments Between Two Strings

## 中文题目

给你两个长度相同的字符串 `s1` 和 `s2`。

**不匹配片段** 是一个 **极大连续** 下标区间，其中每个下标处 `s1` 和 `s2` 的字符都不相同。

返回一个二维数组，其中包含每个不匹配片段对应的 `[sub1, sub2]`，`sub1` 和 `sub2` 分别是 `s1` 和 `s2` 中对应的 **子字符串**。请按片段起始下标的 **递增** 顺序返回。如果没有不匹配片段，则返回一个空数组。

**示例 1：**

**输入：** s1 = "earth", s2 = "empty"

**输出：** \[\["ar","mp"\],\["h","y"\]\]

**解释：**

- 下标 1 和 2 处的字符不同，形成不匹配片段 `["ar","mp"]`。
- 下标 4 处的字符不同，形成不匹配片段 `["h","y"]`。

**示例 2：**

**输入：** s1 = "action", s2 = "nation"

**输出：** \[\["ac","na"\]\]

**解释：**

下标 0 和 1 处的字符不同，形成不匹配片段 `["ac","na"]`。两个字符串中其余位置的字符均相同。

**示例 3：**

**输入：** s1 = "hot", s2 = "hot"

**输出：** \[\]

**解释：**

两个字符串完全相同，因此没有不匹配片段。

**提示：**

- `1 <= s1.length == s2.length <= 100`
- `s1` 和 `s2` 仅由小写英文字母组成。

## English Statement

You are given two strings `s1` and `s2` of the same length.

A **mismatched segment** is a **maximal contiguous** range of indices where the characters of `s1` and `s2` differ at every index.

Return a 2D array containing `[sub1, sub2]` for each mismatched segment, where `sub1` and `sub2` are the corresponding **substrings** from `s1` and `s2`, respectively. Return the segments in **increasing** order of their starting indices. If there are no mismatched segments, return an empty array.

**Example 1:**

**Input:** s1 = "earth", s2 = "empty"

**Output:** \[\["ar","mp"\],\["h","y"\]\]

**Explanation:**

- The characters at indices 1 and 2 differ, forming the mismatched segment `["ar","mp"]`.
- The characters at index 4 differ, forming the mismatched segment `["h","y"]`.

**Example 2:**

**Input:** s1 = "action", s2 = "nation"

**Output:** \[\["ac","na"\]\]

**Explanation:**

The characters at indices 0 and 1 differ, forming the mismatched segment `["ac","na"]`. All remaining characters are equal in both strings.

**Example 3:**

**Input:** s1 = "hot", s2 = "hot"

**Output:** \[\]

**Explanation:**

The two strings are identical, so there are no mismatched segments.

**Constraints:**

- `1 <= s1.length == s2.length <= 100`
- `s1` and `s2` consist of lowercase English letters.

## Hints

- Scan the strings from left to right. Equal characters cannot belong to a mismatched segment.
- When you find a mismatch, continue until the characters match again or the strings end. Add the two substrings covering this entire range, then continue scanning.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findMismatchedSegments(self, s1: str, s2: str) -> list[list[str]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<string>> findMismatchedSegments(string s1, string s2) {
        
    }
};
```
