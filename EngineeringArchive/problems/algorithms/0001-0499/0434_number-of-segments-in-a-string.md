---
id: "434"
slug: "number-of-segments-in-a-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 38.14572260187294
likes: 246
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-segments-in-a-string/"
leetcode_com_url: "https://leetcode.com/problems/number-of-segments-in-a-string/"
---

# 434. 字符串中的单词数 / Number of Segments in a String

## 中文题目

统计字符串中的单词个数，这里的单词指的是连续的不是空格的字符。

请注意，你可以假定字符串里不包括任何不可打印的字符。

**示例:**

```
输入: "Hello, my name is John"
输出: 5
解释: 这里的单词是指连续的不是空格的字符，所以 "Hello," 算作 1 个单词。
```

## English Statement

Given a string `s`, return *the number of segments in the string*.

A **segment** is defined to be a contiguous sequence of **non-space characters**.

**Example 1:**

```
Input: s = "Hello, my name is John"
Output: 5
Explanation: The five segments are ["Hello,", "my", "name", "is", "John"]
```

**Example 2:**

```
Input: s = "Hello"
Output: 1
```

**Constraints:**

- `0 <= s.length <= 300`
- `s` consists of lowercase and uppercase English letters, digits, or one of the following characters `"!@#$%^&*()_+-=',.:"`.
- The only space character in `s` is `' '`.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countSegments(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countSegments(string s) {
        
    }
};
```
