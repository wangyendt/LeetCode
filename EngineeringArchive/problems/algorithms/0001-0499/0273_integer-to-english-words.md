---
id: "273"
slug: "integer-to-english-words"
difficulty: "Hard"
category: "Algorithms"
tags: ["recursion","math","string"]
ac_rate: 37.31882277796885
likes: 352
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/integer-to-english-words/"
leetcode_com_url: "https://leetcode.com/problems/integer-to-english-words/"
---

# 273. 整数转换英文表示 / Integer to English Words

## 中文题目

将非负整数 `num` 转换为其对应的英文表示。

**示例 1：**

```
输入：num = 123
输出："One Hundred Twenty Three"
```

**示例 2：**

```
输入：num = 12345
输出："Twelve Thousand Three Hundred Forty Five"
```

**示例 3：**

```
输入：num = 1234567
输出："One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
```

**提示：**

- `0 <= num <= 231 - 1`

## English Statement

Convert a non-negative integer `num` to its English words representation.

**Example 1:**

```
Input: num = 123
Output: "One Hundred Twenty Three"
```

**Example 2:**

```
Input: num = 12345
Output: "Twelve Thousand Three Hundred Forty Five"
```

**Example 3:**

```
Input: num = 1234567
Output: "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
```

**Constraints:**

- `0 <= num <= 231 - 1`

## Hints

- Did you see a pattern in dividing the number into chunk of words? For example, 123 and 123000.
- Group the number by thousands (3 digits). You can write a helper function that takes a number less than 1000 and convert just that chunk to words.
- There are many edge cases. What are some good test cases? Does your code work with input such as 0? Or 1000010? (middle chunk is zero and should not be printed out)

## Similar Questions

- [整数转罗马数字](https://leetcode.cn/problems/integer-to-roman/) (Medium)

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
