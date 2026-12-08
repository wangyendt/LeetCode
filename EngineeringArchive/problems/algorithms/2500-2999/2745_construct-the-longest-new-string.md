---
id: "2745"
slug: "construct-the-longest-new-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","brainteaser","math","dynamic-programming"]
ac_rate: 60.79938508839354
likes: 39
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/construct-the-longest-new-string/"
leetcode_com_url: "https://leetcode.com/problems/construct-the-longest-new-string/"
---

# 2745. 构造最长的新字符串 / Construct the Longest New String

## 中文题目

给你三个整数 `x` ，`y` 和 `z` 。

这三个整数表示你有 `x` 个 `"AA"` 字符串，`y` 个 `"BB"` 字符串，和 `z` 个 `"AB"` 字符串。你需要选择这些字符串中的部分字符串（可以全部选择也可以一个都不选择），将它们按顺序连接得到一个新的字符串。新字符串不能包含子字符串 `"AAA"` 或者 `"BBB"` 。

请你返回 *新字符串的最大可能长度。*

**子字符串** 是一个字符串中一段连续 **非空** 的字符序列。

**示例 1：**

```
输入：x = 2, y = 5, z = 1
输出：12
解释： 我们可以按顺序连接 "BB" ，"AA" ，"BB" ，"AA" ，"BB" 和 "AB" ，得到新字符串 "BBAABBAABBAB" 。
字符串长度为 12 ，无法得到一个更长的符合题目要求的字符串。
```

**示例 2：**

```
输入：x = 3, y = 2, z = 2
输出：14
解释：我们可以按顺序连接 "AB" ，"AB" ，"AA" ，"BB" ，"AA" ，"BB" 和 "AA" ，得到新字符串 "ABABAABBAABBAA" 。
字符串长度为 14 ，无法得到一个更长的符合题目要求的字符串。
```

**提示：**

- `1 <= x, y, z <= 50`

## English Statement

You are given three integers `x`, `y`, and `z`.

You have `x` strings equal to `"AA"`, `y` strings equal to `"BB"`, and `z` strings equal to `"AB"`. You want to choose some (possibly all or none) of these strings and concatenate them in some order to form a new string. This new string must not contain `"AAA"` or `"BBB"` as a substring.

Return *the maximum possible length of the new string*.

A **substring** is a contiguous **non-empty** sequence of characters within a string.

**Example 1:**

```
Input: x = 2, y = 5, z = 1
Output: 12
Explanation: We can concatenate the strings "BB", "AA", "BB", "AA", "BB", and "AB" in that order. Then, our new string is "BBAABBAABBAB". 
That string has length 12, and we can show that it is impossible to construct a string of longer length.
```

**Example 2:**

```
Input: x = 3, y = 2, z = 2
Output: 14
Explanation: We can concatenate the strings "AB", "AB", "AA", "BB", "AA", "BB", and "AA" in that order. Then, our new string is "ABABAABBAABBAA". 
That string has length 14, and we can show that it is impossible to construct a string of longer length.
```

**Constraints:**

- `1 <= x, y, z <= 50`

## Hints

- It can be proved that ALL “AB”s can be used in the optimal solution. (1) If the final string starts with 'A', we can put all unused “AB”s at the very beginning. (2) If the final string starts with 'B' (meaning) it starts with “BB”, we can put all unused “AB”s after the 2nd 'B'.
- Using “AB” doesn’t increase the number of “AA”s or “BB”s we can use. If we put an “AB” after “BB”, then we still need to append “AA” as before, so it doesn’t change the state.
- We only need to consider strings “AA” and “BB”; we can either use the pattern “AABBAABB…” or the pattern “BBAABBAA…”, depending on which one of x and y is larger.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestString(self, x: int, y: int, z: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestString(int x, int y, int z) {
        
    }
};
```
