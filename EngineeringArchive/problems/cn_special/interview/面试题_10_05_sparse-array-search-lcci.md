---
id: "面试题 10.05"
slug: "sparse-array-search-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["array","string","binary-search"]
ac_rate: 57.687951512183176
likes: 91
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sparse-array-search-lcci/"
leetcode_com_url: "https://leetcode.com/problems/sparse-array-search-lcci/"
---

# 面试题 10.05. 稀疏数组搜索 / Sparse Array Search LCCI

## 中文题目

稀疏数组搜索。有个排好序的字符串数组，其中散布着一些空字符串，编写一种方法，找出给定字符串的位置。

**示例 1：**

```
 输入：words = ["at", "", "", "", "ball", "", "", "car", "", "","dad", "", ""], s = "ta"
 输出：-1
 说明：不存在返回-1。
```

**示例 2：**

```
 输入：words = ["at", "", "", "", "ball", "", "", "car", "", "","dad", "", ""], s = "ball"
 输出：4
```

**提示:**

1. words的长度在\[1, 1000000\]之间

## English Statement

Given a sorted array of strings that is interspersed with empty strings, write a method to find the location of a given string.

**Example1:**

```
 Input: words = ["at", "", "", "", "ball", "", "", "car", "", "","dad", "", ""], s = "ta"
 Output: -1
 Explanation: Return -1 if s is not in words.
```

**Example2:**

```
 Input: words = ["at", "", "", "", "ball", "", "", "car", "", "","dad", "", ""], s = "ball"
 Output: 4
```

**Note:**

1. `1 <= words.length <= 1000000`

## Hints

- 尝试修改二分查找来处理这个问题。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findString(self, words: List[str], s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findString(vector<string>& words, string s) {
        
    }
};
```
