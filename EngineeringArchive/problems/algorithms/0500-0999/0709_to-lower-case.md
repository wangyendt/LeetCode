---
id: "709"
slug: "to-lower-case"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 75.33883653074855
likes: 285
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/to-lower-case/"
leetcode_com_url: "https://leetcode.com/problems/to-lower-case/"
---

# 709. 转换成小写字母 / To Lower Case

## 中文题目

给你一个字符串 `s` ，将该字符串中的大写字母转换成相同的小写字母，返回新的字符串。

**示例 1：**

```
输入：s = "Hello"
输出："hello"
```

**示例 2：**

```
输入：s = "here"
输出："here"
```

**示例 3：**

```
输入：s = "LOVELY"
输出："lovely"
```

**提示：**

- `1 <= s.length <= 100`
- `s` 由 ASCII 字符集中的可打印字符组成

## English Statement

Given a string `s`, return *the string after replacing every uppercase letter with the same lowercase letter*.

**Example 1:**

```
Input: s = "Hello"
Output: "hello"
```

**Example 2:**

```
Input: s = "here"
Output: "here"
```

**Example 3:**

```
Input: s = "LOVELY"
Output: "lovely"
```

**Constraints:**

- `1 <= s.length <= 100`
- `s` consists of printable ASCII characters.

## Hints

- Most languages support lowercase conversion for a string data type. However, that is certainly not the purpose of the problem. Think about how the implementation of the lowercase function call can be done easily.
- **Think ASCII!**
- Think about the different capital letters and their ASCII codes and how that relates to their lowercase counterparts. Does there seem to be any pattern there? Any mathematical relationship that we can use?

## Similar Questions

- [将标题首字母大写](https://leetcode.cn/problems/capitalize-the-title/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def toLowerCase(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string toLowerCase(string s) {
        
    }
};
```
