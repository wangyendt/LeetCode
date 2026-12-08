---
id: "387"
slug: "first-unique-character-in-a-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["queue","hash-table","string","counting"]
ac_rate: 57.88136051478938
likes: 805
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/first-unique-character-in-a-string/"
leetcode_com_url: "https://leetcode.com/problems/first-unique-character-in-a-string/"
---

# 387. 字符串中的第一个唯一字符 / First Unique Character in a String

## 中文题目

给定一个字符串 `s` ，找到 *它的第一个不重复的字符，并返回它的索引* 。如果不存在，则返回 `-1` 。

**示例 1：**

```
输入: s = "leetcode"
输出: 0
```

**示例 2:**

```
输入: s = "loveleetcode"
输出: 2
```

**示例 3:**

```
输入: s = "aabb"
输出: -1
```

**提示:**

- `1 <= s.length <= 105`
- `s` 只包含小写字母

## English Statement

Given a string `s`, find the **first** non-repeating character in it and return its index. If it **does not** exist, return `-1`.

**Example 1:**

**Input:** s = "leetcode"

**Output:** 0

**Explanation:**

The character `'l'` at index 0 is the first character that does not occur at any other index.

**Example 2:**

**Input:** s = "loveleetcode"

**Output:** 2

**Example 3:**

**Input:** s = "aabb"

**Output:** -1

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of only lowercase English letters.

## Hints

_No hints available._

## Similar Questions

- [根据字符出现频率排序](https://leetcode.cn/problems/sort-characters-by-frequency/) (Medium)
- [第一个出现两次的字母](https://leetcode.cn/problems/first-letter-to-appear-twice/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def firstUniqChar(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int firstUniqChar(string s) {
        
    }
};
```
