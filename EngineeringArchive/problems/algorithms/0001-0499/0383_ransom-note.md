---
id: "383"
slug: "ransom-note"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string","counting"]
ac_rate: 68.4180502042768
likes: 1040
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/ransom-note/"
leetcode_com_url: "https://leetcode.com/problems/ransom-note/"
---

# 383. 赎金信 / Ransom Note

## 中文题目

给你两个字符串：`ransomNote` 和 `magazine` ，判断 `ransomNote` 能不能由 `magazine` 里面的字符构成。

如果可以，返回 `true` ；否则返回 `false` 。

`magazine` 中的每个字符只能在 `ransomNote` 中使用一次。

**示例 1：**

```
输入：ransomNote = "a", magazine = "b"
输出：false
```

**示例 2：**

```
输入：ransomNote = "aa", magazine = "ab"
输出：false
```

**示例 3：**

```
输入：ransomNote = "aa", magazine = "aab"
输出：true
```

**提示：**

- `1 <= ransomNote.length, magazine.length <= 105`
- `ransomNote` 和 `magazine` 由小写英文字母组成

## English Statement

Given two strings `ransomNote` and `magazine`, return `true` *if* `ransomNote` *can be constructed by using the letters from* `magazine` *and* `false` *otherwise*.

Each letter in `magazine` can only be used once in `ransomNote`.

**Example 1:**

```
Input: ransomNote = "a", magazine = "b"
Output: false
```

**Example 2:**

```
Input: ransomNote = "aa", magazine = "ab"
Output: false
```

**Example 3:**

```
Input: ransomNote = "aa", magazine = "aab"
Output: true
```

**Constraints:**

- `1 <= ransomNote.length, magazine.length <= 105`
- `ransomNote` and `magazine` consist of lowercase English letters.

## Hints

_No hints available._

## Similar Questions

- [贴纸拼词](https://leetcode.cn/problems/stickers-to-spell-word/) (Hard)
- [拼写单词](https://leetcode.cn/problems/find-words-that-can-be-formed-by-characters/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canConstruct(string ransomNote, string magazine) {
        
    }
};
```
