---
id: "面试题 01.05"
slug: "one-away-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["two-pointers","string"]
ac_rate: 34.58818677789871
likes: 275
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/one-away-lcci/"
leetcode_com_url: "https://leetcode.com/problems/one-away-lcci/"
---

# 面试题 01.05. 一次编辑 / One Away LCCI

## 中文题目

字符串有三种编辑操作:插入一个英文字符、删除一个英文字符或者替换一个英文字符。 给定两个字符串，编写一个函数判定它们是否只需要一次(或者零次)编辑。

**示例 1：**

```
输入：
first = "pale"
second = "ple"
输出：True
```

**示例 2：**

```
输入：
first = "pales"
second = "pal"
输出：False
```

## English Statement

There are three types of edits that can be performed on strings: insert a character, remove a character, or replace a character. Given two strings, write a function to check if they are one edit (or zero edits) away.

**Example 1:**

```
Input: 
first = "pale"
second = "ple"
Output: True
```

**Example 2:**

```
Input: 
first = "pales"
second = "pal"
Output: False
```

## Hints

- 从容易的事情开始。你能分别检查一下每一个条件吗？
- “插入字符”选项和“删除字符”选项之间是何关系？这些需要分开检查吗？
- 你能一次完成三次检查吗？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def oneEditAway(self, first: str, second: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool oneEditAway(string first, string second) {
        
    }
};
```
