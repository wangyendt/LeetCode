---
id: "316"
slug: "remove-duplicate-letters"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","string","monotonic-stack"]
ac_rate: 50.71150809149417
likes: 1208
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/remove-duplicate-letters/"
leetcode_com_url: "https://leetcode.com/problems/remove-duplicate-letters/"
---

# 316. 去除重复字母 / Remove Duplicate Letters

## 中文题目

给你一个字符串 `s` ，请你去除字符串中重复的字母，使得每个字母只出现一次。必须保留未删除字母的相对顺序。需保证 **返回结果的字典序最小**（要求不能打乱其他字符的相对位置）。

**示例 1：**

```
输入：s = "bcabc"
输出："abc"
```

**示例 2：**

```
输入：s = "cbacdcbc"
输出："acdb"
```

**提示：**

- `1 <= s.length <= 104`
- `s` 由小写英文字母组成

**注意：**该题与 1081 [https://leetcode.cn/problems/smallest-subsequence-of-distinct-characters](https://leetcode.cn/problems/smallest-subsequence-of-distinct-characters) 相同

## English Statement

Given a string `s`, remove duplicate letters so that every letter appears once and only once. The relative order of the letters that were not removed must be preserved. You must make sure your result is **the smallest in lexicographical order** among all possible results.

**Example 1:**

```
Input: s = "bcabc"
Output: "abc"
```

**Example 2:**

```
Input: s = "cbacdcbc"
Output: "acdb"
```

**Constraints:**

- `1 <= s.length <= 104`
- `s` consists of lowercase English letters.

**Note:** This question is the same as 1081: [https://leetcode.com/problems/smallest-subsequence-of-distinct-characters/](https://leetcode.com/problems/smallest-subsequence-of-distinct-characters/)

## Hints

- Greedily try to add one missing character. How to check if adding some character will not cause problems ? Use bit-masks to check whether you will be able to complete the sub-sequence if you add the character at some index i.

## Similar Questions

- [含特定字母的最小子序列](https://leetcode.cn/problems/smallest-k-length-subsequence-with-occurrences-of-a-letter/) (Hard)
- [删除重复字符后的字典序最小字符串](https://leetcode.cn/problems/lexicographically-smallest-string-after-deleting-duplicate-characters/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string removeDuplicateLetters(string s) {
        
    }
};
```
