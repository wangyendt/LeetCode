---
id: "面试题 01.02"
slug: "check-permutation-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["hash-table","string","sorting"]
ac_rate: 65.7138691640081
likes: 191
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-permutation-lcci/"
leetcode_com_url: "https://leetcode.com/problems/check-permutation-lcci/"
---

# 面试题 01.02. 判定是否互为字符重排 / Check Permutation LCCI

## 中文题目

给定两个由小写字母组成的字符串 `s1` 和 `s2`，请编写一个程序，确定其中一个字符串的字符重新排列后，能否变成另一个字符串。

**示例 1：**

```
输入: s1 = "abc", s2 = "bca"
输出: true 
```

**示例 2：**

```
输入: s1 = "abc", s2 = "bad"
输出: false
```

**说明：**

- ` 0 <= len(s1) <= 100  `
- ` 0 <= len(s2) <= 100  `

## English Statement

Given two strings,write a method to decide if one is a permutation of the other.

**Example 1:**

```
Input: s1 = "abc", s2 = "bca"
Output: true
```

**Example 2:**

```
Input: s1 = "abc", s2 = "bad"
Output: false
```

**Note:**

1. ` 0 <= len(s1) <= 100  `
2. `0 <= len(s2) <= 100`

## Hints

- 描述两个字符串是否互为字符重排的含义。现在，看看你提供的定义，你能否根据这个定义检查字符串
- 有一种解法需要O(NlogN)的时间。另一种解法需要使用一些空间，但需要运行时间为O(N)
- 散列表有用吗
- 两个重排的字符串应该具有相同的字符，但顺序不同。你可以让它们的顺序一样吗？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def CheckPermutation(self, s1: str, s2: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool CheckPermutation(string s1, string s2) {
        
    }
};
```
