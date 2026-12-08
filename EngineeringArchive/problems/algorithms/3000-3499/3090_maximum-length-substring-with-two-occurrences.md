---
id: "3090"
slug: "maximum-length-substring-with-two-occurrences"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","string","sliding-window"]
ac_rate: 73.88164109677497
likes: 57
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-length-substring-with-two-occurrences/"
leetcode_com_url: "https://leetcode.com/problems/maximum-length-substring-with-two-occurrences/"
---

# 3090. 每个字符最多出现两次的最长子字符串 / Maximum Length Substring With Two Occurrences

## 中文题目

给你一个字符串 `s` ，请找出满足每个字符最多出现两次的最长子字符串，并返回该子字符串的 **最大** 长度。

**示例 1：**

**输入：** s = "bcbbbcba"

**输出：** 4

**解释：**

以下子字符串长度为 4，并且每个字符最多出现两次：`"bcbbbcba"`。

**示例 2：**

**输入：** s = "aaaa"

**输出：** 2

**解释：**

以下子字符串长度为 2，并且每个字符最多出现两次：`"aaaa"`。

**提示：**

- `2 <= s.length <= 100`
- `s` 仅由小写英文字母组成。

## English Statement

Given a string `s`, return the **maximum** length of a substring such that it contains *at most two occurrences* of each character.

**Example 1:**

**Input:** s = "bcbbbcba"

**Output:** 4

**Explanation:**

The following substring has a length of 4 and contains at most two occurrences of each character: `"bcbbbcba"`.

**Example 2:**

**Input:** s = "aaaa"

**Output:** 2

**Explanation:**

The following substring has a length of 2 and contains at most two occurrences of each character: `"aaaa"`.

**Constraints:**

- `2 <= s.length <= 100`
- `s` consists only of lowercase English letters.

## Hints

- We can try all substrings by brute-force since the constraints are very small.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumLengthSubstring(string s) {
        
    }
};
```
