---
id: "面试题 16.08"
slug: "english-int-lcci"
difficulty: "Hard"
category: "LCCI"
tags: ["recursion","math","string"]
ac_rate: 40.57252755381315
likes: 27
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/english-int-lcci/"
leetcode_com_url: "https://leetcode.com/problems/english-int-lcci/"
---

# 面试题 16.08. 整数的英语表示 / English Int LCCI

## 中文题目

给定一个整数，打印该整数的英文描述。

**示例 1：**

```
输入：123
输出："One Hundred Twenty Three"
```

**示例 2：**

```
输入：12345
输出："Twelve Thousand Three Hundred Forty Five"
```

**示例 3：**

```
输入：1234567
输出："One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
```

**示例 4：**

```
输入：1234567891
输出："One Billion Two Hundred Thirty Four Million Five Hundred Sixty Seven Thousand Eight Hundred Ninety One"
```

注意：本题与 273 题相同：[https://leetcode.cn/problems/integer-to-english-words/](https://leetcode.cn/problems/integer-to-english-words/)

## English Statement

Given any integer, print an English phrase that describes the integer (e.g., "One Thousand Two Hundred Thirty Four").

**Example 1:**

```
Input: 123
Output: "One Hundred Twenty Three"
```

**Example 2:**

```
Input: 12345
Output: "Twelve Thousand Three Hundred Forty Five"
```

**Example 3:**

```
Input: 1234567
Output: "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
```

**Example 4:**

```
Input: 1234567891
Output: "One Billion Two Hundred Thirty Four Million Five Hundred Sixty Seven Thousand Eight Hundred Ninety One"
```

## Hints

- 试着从三位作为一段的角度思考。
- 你考虑过负数吗？你的解决方案是否适用于100 030 000这样的值？
- 考虑把一个数字分成由3位数组成的序列。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numberToWords(self, num: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string numberToWords(int num) {
        
    }
};
```
