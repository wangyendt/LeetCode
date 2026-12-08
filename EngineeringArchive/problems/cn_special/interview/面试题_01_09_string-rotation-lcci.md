---
id: "面试题 01.09"
slug: "string-rotation-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["string","string-matching"]
ac_rate: 53.56154445549077
likes: 266
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/string-rotation-lcci/"
leetcode_com_url: "https://leetcode.com/problems/string-rotation-lcci/"
---

# 面试题 01.09. 字符串轮转 / String Rotation LCCI

## 中文题目

字符串轮转。给定两个字符串`s1`和`s2`，请编写代码检查`s2`是否为`s1`旋转而成（比如，`waterbottle`是`erbottlewat`旋转后的字符串）。

**示例 1：**

```
 输入：s1 = "waterbottle", s2 = "erbottlewat"
 输出：True
```

**示例 2：**

```
 输入：s1 = "aa", s2 = "aba"
 输出：False
```

**提示：**

1. 字符串长度在\[0, 100000\]范围内。

**说明:**

1. 你能只调用一次检查子串的方法吗？

## English Statement

Given two strings, `s1` and `s2`, write code to check if `s2` is a rotation of `s1` (e.g.,"waterbottle" is a rotation of"erbottlewat"). Can you use only one call to the method that checks if one word is a substring of another?

**Example 1:**

```
Input: s1 = "waterbottle", s2 = "erbottlewat"
Output: True
```

**Example 2:**

```
Input: s1 = "aa", s2 = "aba"
Output: False
```

**Note:**

1. `0 <= s1.length, s2.length <= 100000`

## Hints

- 如果一个字符串是另一个字符串的旋转，那么它就是在某个特定点上的旋转。例如，字符串waterbottle在3处的旋转意味着在第三个字符处切割waterbottle，并在左半部分（wat）之前放置右半部分（erbottle）。
- 本质上，我们是在寻找是否有一种方式可以把第一个字符串分成两部分，即x和y，如此一来，第一个字符串就是xy，第二个字符串就是yx。例如，x = wat，y = erbottle。那么，第一个字符串xy = waterbottle，第二个字符串yx = erbottlewat。
- 想想前面的提示。再想想当你将erbottlewat与它本身连接会发生什么。你得到了erbottlewaterbottlewat。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isFlipedString(self, s1: str, s2: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isFlipedString(string s1, string s2) {
        
    }
};
```
