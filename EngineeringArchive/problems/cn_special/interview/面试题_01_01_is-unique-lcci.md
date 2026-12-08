---
id: "面试题 01.01"
slug: "is-unique-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["bit-manipulation","hash-table","string","sorting"]
ac_rate: 71.43131924023008
likes: 375
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/is-unique-lcci/"
leetcode_com_url: "https://leetcode.com/problems/is-unique-lcci/"
---

# 面试题 01.01. 判定字符是否唯一 / Is Unique LCCI

## 中文题目

实现一个算法，确定一个字符串 `s` 的所有字符是否全都不同。

**示例 1：**

```
输入: s = "leetcode"
输出: false 
```

**示例 2：**

```
输入: s = "abc"
输出: true
```

**限制：**

- ` 0 <= len(s) <= 100  `
- `s[i]`仅包含小写字母
- 如果你不使用额外的数据结构，会很加分。

## English Statement

Implement an algorithm to determine if a string has all unique characters. What if you cannot use additional data structures?

**Example 1:**

```
Input: s = "leetcode"
Output: false
```

**Example 2:**

```
Input: s = "abc"
Output: true
```

**Note:**

- ` 0 <= len(s) <= 100  `

## Hints

- 试试散列表
- 位向量有用吗？
- 你能用O(NlogN)的时间复杂度解决它吗？这样的解法会是什么样呢？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isUnique(self, astr: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isUnique(string astr) {
        
    }
};
```
