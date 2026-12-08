---
id: "567"
slug: "permutation-in-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","two-pointers","string","sliding-window"]
ac_rate: 46.758445833240664
likes: 1127
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/permutation-in-string/"
leetcode_com_url: "https://leetcode.com/problems/permutation-in-string/"
---

# 567. 字符串的排列 / Permutation in String

## 中文题目

给你两个字符串 `s1` 和 `s2` ，写一个函数来判断 `s2` 是否包含 `s1` 的 排列。如果是，返回 `true` ；否则，返回 `false` 。

换句话说，`s1` 的排列之一是 `s2` 的 **子串** 。

**示例 1：**

```
输入：s1 = "ab" s2 = "eidbaooo"
输出：true
解释：s2 包含 s1 的排列之一 ("ba").
```

**示例 2：**

```
输入：s1= "ab" s2 = "eidboaoo"
输出：false
```

**提示：**

- `1 <= s1.length, s2.length <= 104`
- `s1` 和 `s2` 仅包含小写字母

## English Statement

Given two strings `s1` and `s2`, return `true` if `s2` contains a permutation of `s1`, or `false` otherwise.

In other words, return `true` if one of `s1`'s permutations is the substring of `s2`.

**Example 1:**

```
Input: s1 = "ab", s2 = "eidbaooo"
Output: true
Explanation: s2 contains one permutation of s1 ("ba").
```

**Example 2:**

```
Input: s1 = "ab", s2 = "eidboaoo"
Output: false
```

**Constraints:**

- `1 <= s1.length, s2.length <= 104`
- `s1` and `s2` consist of lowercase English letters.

## Hints

- Obviously, brute force will result in TLE. Think of something else.
- How will you check whether one string is a permutation of another string?
- One way is to sort the string and then compare. But, Is there a better way?
- If one string is a permutation of another string then they must have one common metric. What is that?
- Both strings must have same character frequencies, if one is permutation of another. Which data structure should be used to store frequencies?
- What about hash table? An array of size 26?

## Similar Questions

- [最小覆盖子串](https://leetcode.cn/problems/minimum-window-substring/) (Hard)
- [找到字符串中所有字母异位词](https://leetcode.cn/problems/find-all-anagrams-in-a-string/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkInclusion(string s1, string s2) {
        
    }
};
```
