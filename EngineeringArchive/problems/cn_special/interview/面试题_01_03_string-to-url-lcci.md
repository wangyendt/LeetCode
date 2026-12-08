---
id: "面试题 01.03"
slug: "string-to-url-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["string"]
ac_rate: 58.09031131013526
likes: 132
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/string-to-url-lcci/"
leetcode_com_url: "https://leetcode.com/problems/string-to-url-lcci/"
---

# 面试题 01.03. URL化 / String to URL LCCI

## 中文题目

URL化。编写一种方法，将字符串中的空格全部替换为`%20`。假定该字符串尾部有足够的空间存放新增字符，并且知道字符串的“真实”长度。（注：用`Java`实现的话，请使用字符数组实现，以便直接在数组上操作。）

**示例 1：**

```
输入："Mr John Smith    ", 13
输出："Mr%20John%20Smith"
```

**示例 2：**

```
输入："               ", 5
输出："%20%20%20%20%20"
```

**提示：**

- 字符串长度在 \[0, 500000\] 范围内。

## English Statement

Write a method to replace all spaces in a string with '%20'. You may assume that the string has sufficient space at the end to hold the additional characters,and that you are given the "true" length of the string. (Note: If implementing in Java,please use a character array so that you can perform this operation in place.)

**Example 1:**

```
Input: "Mr John Smith ", 13
Output: "Mr%20John%20Smith"
```

**Example 2:**

```
Input: "               ", 5
Output: "%20%20%20%20%20"
```

**Note:**

1. `0 <= S.length <= 500000`

## Hints

- 从尾到头开始修改字符串通常最容易。
- 你可能需要知道空格的数量。你能数一下吗？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def replaceSpaces(self, S: str, length: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string replaceSpaces(string S, int length) {
        
    }
};
```
