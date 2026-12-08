---
id: "1417"
slug: "reformat-the-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 55.011340260562264
likes: 105
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/reformat-the-string/"
leetcode_com_url: "https://leetcode.com/problems/reformat-the-string/"
---

# 1417. 重新格式化字符串 / Reformat The String

## 中文题目

给你一个混合了数字和字母的字符串 `s`，其中的字母均为小写英文字母。

请你将该字符串重新格式化，使得任意两个相邻字符的类型都不同。也就是说，字母后面应该跟着数字，而数字后面应该跟着字母。

请你返回 **重新格式化后** 的字符串；如果无法按要求重新格式化，则返回一个 **空字符串** 。

**示例 1：**

```
输入：s = "a0b1c2"
输出："0a1b2c"
解释："0a1b2c" 中任意两个相邻字符的类型都不同。 "a0b1c2", "0a1b2c", "0c2a1b" 也是满足题目要求的答案。
```

**示例 2：**

```
输入：s = "leetcode"
输出：""
解释："leetcode" 中只有字母，所以无法满足重新格式化的条件。
```

**示例 3：**

```
输入：s = "1229857369"
输出：""
解释："1229857369" 中只有数字，所以无法满足重新格式化的条件。
```

**示例 4：**

```
输入：s = "covid2019"
输出："c2o0v1i9d"
```

**示例 5：**

```
输入：s = "ab123"
输出："1a2b3"
```

**提示：**

- `1 <= s.length <= 500`
- `s` 仅由小写英文字母和/或数字组成。

## English Statement

You are given an alphanumeric string `s`. (**Alphanumeric string** is a string consisting of lowercase English letters and digits).

You have to find a permutation of the string where no letter is followed by another letter and no digit is followed by another digit. That is, no two adjacent characters have the same type.

Return *the reformatted string* or return **an empty string** if it is impossible to reformat the string.

**Example 1:**

```
Input: s = "a0b1c2"
Output: "0a1b2c"
Explanation: No two adjacent characters have the same type in "0a1b2c". "a0b1c2", "0a1b2c", "0c2a1b" are also valid permutations.
```

**Example 2:**

```
Input: s = "leetcode"
Output: ""
Explanation: "leetcode" has only characters so we cannot separate them by digits.
```

**Example 3:**

```
Input: s = "1229857369"
Output: ""
Explanation: "1229857369" has only digits so we cannot separate them by characters.
```

**Constraints:**

- `1 <= s.length <= 500`
- `s` consists of only lowercase English letters and/or digits.

## Hints

- Count the number of letters and digits in the string. if cntLetters - cntDigits has any of the values \[-1, 0, 1\] we have an answer, otherwise we don't have any answer.
- Build the string anyway as you wish. Keep in mind that you need to start with the type that has more characters if cntLetters ≠ cntDigits.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def reformat(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string reformat(string s) {
        
    }
};
```
