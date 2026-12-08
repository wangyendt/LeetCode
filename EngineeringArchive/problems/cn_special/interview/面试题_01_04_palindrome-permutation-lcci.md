---
id: "面试题 01.04"
slug: "palindrome-permutation-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["bit-manipulation","hash-table","string"]
ac_rate: 53.12272038606139
likes: 143
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/palindrome-permutation-lcci/"
leetcode_com_url: "https://leetcode.com/problems/palindrome-permutation-lcci/"
---

# 面试题 01.04. 回文排列 / Palindrome Permutation LCCI

## 中文题目

给定一个字符串，编写一个函数判定其是否为某个回文串的排列之一。

回文串是指正反两个方向都一样的单词或短语。排列是指字母的重新排列。

回文串不一定是字典当中的单词。

**示例1：**

```
输入："tactcoa"
输出：true（排列有"tacocat"、"atcocta"，等等）
```

## English Statement

Given a string, write a function to check if it is a permutation of a palindrome. A palindrome is a word or phrase that is the same forwards and backwards. A permutation is a rearrangement of letters. The palindrome does not need to be limited to just dictionary words.

**Example1:**

```
Input: "tactcoa"
Output: true（permutations: "tacocat"、"atcocta", etc.）
```

## Hints

- 你不必且也不应该生成所有的排列。这将极为低效。
- 作为回文排列的字符串有什么特征？
- 你试过散列表吗？你应该能把它降到O(N)的时间。
- 使用位向量可以减少空间使用吗？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def canPermutePalindrome(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canPermutePalindrome(string s) {
        
    }
};
```
