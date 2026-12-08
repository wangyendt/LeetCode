---
id: "242"
slug: "valid-anagram"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string","sorting"]
ac_rate: 67.23204708844152
likes: 1129
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/valid-anagram/"
leetcode_com_url: "https://leetcode.com/problems/valid-anagram/"
---

# 242. 有效的字母异位词 / Valid Anagram

## 中文题目

给定两个字符串 `s` 和 `t` ，编写一个函数来判断 `t` 是否是 `s` 的 字母异位词。

**示例 1:**

```
输入: s = "anagram", t = "nagaram"
输出: true
```

**示例 2:**

```
输入: s = "rat", t = "car"
输出: false
```

**提示:**

- `1 <= s.length, t.length <= 5 * 104`
- `s` 和 `t` 仅包含小写字母

**进阶:** 如果输入字符串包含 unicode 字符怎么办？你能否调整你的解法来应对这种情况？

## English Statement

Given two strings `s` and `t`, return `true` if `t` is an anagram of `s`, and `false` otherwise.

**Example 1:**

**Input:** s = "anagram", t = "nagaram"

**Output:** true

**Example 2:**

**Input:** s = "rat", t = "car"

**Output:** false

**Constraints:**

- `1 <= s.length, t.length <= 5 * 104`
- `s` and `t` consist of lowercase English letters.

**Follow up:** What if the inputs contain Unicode characters? How would you adapt your solution to such a case?

## Hints

_No hints available._

## Similar Questions

- [字母异位词分组](https://leetcode.cn/problems/group-anagrams/) (Medium)
- [回文排列](https://leetcode.cn/problems/palindrome-permutation/) (Easy)
- [找到字符串中所有字母异位词](https://leetcode.cn/problems/find-all-anagrams-in-a-string/) (Medium)
- [移除字母异位词后的结果数组](https://leetcode.cn/problems/find-resultant-array-after-removing-anagrams/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isAnagram(string s, string t) {
        
    }
};
```
