---
id: "3110"
slug: "score-of-a-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 89.01972401194796
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/score-of-a-string/"
leetcode_com_url: "https://leetcode.com/problems/score-of-a-string/"
---

# 3110. 字符串的分数 / Score of a String

## 中文题目

给你一个字符串 `s` 。一个字符串的 **分数** 定义为相邻字符 **ASCII** 码差值绝对值的和。

请你返回 `s` 的 **分数** 。

**示例 1：**

**输入：**s = "hello"

**输出：**13

**解释：**

`s` 中字符的 **ASCII** 码分别为：`'h' = 104` ，`'e' = 101` ，`'l' = 108` ，`'o' = 111` 。所以 `s` 的分数为 `|104 - 101| + |101 - 108| + |108 - 108| + |108 - 111| = 3 + 7 + 0 + 3 = 13` 。

**示例 2：**

**输入：**s = "zaz"

**输出：**50

**解释：**

`s` 中字符的 **ASCII** 码分别为：`'z' = 122` ，`'a' = 97` 。所以 `s` 的分数为 `|122 - 97| + |97 - 122| = 25 + 25 = 50` 。

**提示：**

- `2 <= s.length <= 100`
- `s` 只包含小写英文字母。

## English Statement

You are given a string `s`. The **score** of a string is defined as the sum of the absolute difference between the **ASCII** values of adjacent characters.

Return the **score** of `s`.

**Example 1:**

**Input:** s = "hello"

**Output:** 13

**Explanation:**

The **ASCII** values of the characters in `s` are: `'h' = 104`, `'e' = 101`, `'l' = 108`, `'o' = 111`. So, the score of `s` would be `|104 - 101| + |101 - 108| + |108 - 108| + |108 - 111| = 3 + 7 + 0 + 3 = 13`.

**Example 2:**

**Input:** s = "zaz"

**Output:** 50

**Explanation:**

The **ASCII** values of the characters in `s` are: `'z' = 122`, `'a' = 97`. So, the score of `s` would be `|122 - 97| + |97 - 122| = 25 + 25 = 50`.

**Constraints:**

- `2 <= s.length <= 100`
- `s` consists only of lowercase English letters.

## Hints

- Sum the difference between all the adjacent characters by just taking the absolute difference of their ASCII values.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def scoreOfString(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int scoreOfString(string s) {
        
    }
};
```
