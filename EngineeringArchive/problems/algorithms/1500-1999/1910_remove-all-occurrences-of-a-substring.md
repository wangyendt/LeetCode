---
id: "1910"
slug: "remove-all-occurrences-of-a-substring"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","string","simulation"]
ac_rate: 67.33928693162451
likes: 40
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/remove-all-occurrences-of-a-substring/"
leetcode_com_url: "https://leetcode.com/problems/remove-all-occurrences-of-a-substring/"
---

# 1910. 删除一个字符串中所有出现的给定子字符串 / Remove All Occurrences of a Substring

## 中文题目

给你两个字符串 `s` 和 `part` ，请你对 `s` 反复执行以下操作直到 **所有** 子字符串 `part` 都被删除：

- 找到 `s` 中 **最左边** 的子字符串 `part` ，并将它从 `s` 中删除。

请你返回从 `s` 中删除所有 `part` 子字符串以后得到的剩余字符串。

一个 **子字符串** 是一个字符串中连续的字符序列。

**示例 1：**

```
输入：s = "daabcbaabcbc", part = "abc"
输出："dab"
解释：以下操作按顺序执行：
- s = "daabcbaabcbc" ，删除下标从 2 开始的 "abc" ，得到 s = "dabaabcbc" 。
- s = "dabaabcbc" ，删除下标从 4 开始的 "abc" ，得到 s = "dababc" 。
- s = "dababc" ，删除下标从 3 开始的 "abc" ，得到 s = "dab" 。
此时 s 中不再含有子字符串 "abc" 。
```

**示例 2：**

```
输入：s = "axxxxyyyyb", part = "xy"
输出："ab"
解释：以下操作按顺序执行：
- s = "axxxxyyyyb" ，删除下标从 4 开始的 "xy" ，得到 s = "axxxyyyb" 。
- s = "axxxyyyb" ，删除下标从 3 开始的 "xy" ，得到 s = "axxyyb" 。
- s = "axxyyb" ，删除下标从 2 开始的 "xy" ，得到 s = "axyb" 。
- s = "axyb" ，删除下标从 1 开始的 "xy" ，得到 s = "ab" 。
此时 s 中不再含有子字符串 "xy" 。
```

**提示：**

- `1 <= s.length <= 1000`
- `1 <= part.length <= 1000`
- `s`​​​​​​ 和 `part` 只包小写英文字母。

## English Statement

Given two strings `s` and `part`, perform the following operation on `s` until **all** occurrences of the substring `part` are removed:

- Find the **leftmost** occurrence of the substring `part` and **remove** it from `s`.

Return `s` *after removing all occurrences of* `part`.

A **substring** is a contiguous sequence of characters in a string.

**Example 1:**

```
Input: s = "daabcbaabcbc", part = "abc"
Output: "dab"
Explanation: The following operations are done:
- s = "daabcbaabcbc", remove "abc" starting at index 2, so s = "dabaabcbc".
- s = "dabaabcbc", remove "abc" starting at index 4, so s = "dababc".
- s = "dababc", remove "abc" starting at index 3, so s = "dab".
Now s has no occurrences of "abc".
```

**Example 2:**

```
Input: s = "axxxxyyyyb", part = "xy"
Output: "ab"
Explanation: The following operations are done:
- s = "axxxxyyyyb", remove "xy" starting at index 4 so s = "axxxyyyb".
- s = "axxxyyyb", remove "xy" starting at index 3 so s = "axxyyb".
- s = "axxyyb", remove "xy" starting at index 2 so s = "axyb".
- s = "axyb", remove "xy" starting at index 1 so s = "ab".
Now s has no occurrences of "xy".
```

**Constraints:**

- `1 <= s.length <= 1000`
- `1 <= part.length <= 1000`
- `s`​​​​​​ and `part` consists of lowercase English letters.

## Hints

- Note that a new occurrence of pattern can appear if you remove an old one, For example, s = "ababcc" and pattern = "abc".
- You can maintain a stack of characters and if the last character of the pattern size in the stack match the pattern remove them

## Similar Questions

- [对字母串可执行的最大删除数](https://leetcode.cn/problems/maximum-deletions-on-a-string/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def removeOccurrences(self, s: str, part: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string removeOccurrences(string s, string part) {
        
    }
};
```
