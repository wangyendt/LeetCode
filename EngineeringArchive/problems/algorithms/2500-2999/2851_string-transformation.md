---
id: "2851"
slug: "string-transformation"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","string","dynamic-programming","string-matching"]
ac_rate: 45.69058781103498
likes: 33
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/string-transformation/"
leetcode_com_url: "https://leetcode.com/problems/string-transformation/"
---

# 2851. 字符串转换 / String Transformation

## 中文题目

给你两个长度都为 `n` 的字符串 `s` 和 `t` 。你可以对字符串 `s` 执行以下操作：

- 将 `s` 长度为 `l` （`0 < l < n`）的 **后缀字符串** 删除，并将它添加在 `s` 的开头。  
   比方说，`s = 'abcd'` ，那么一次操作中，你可以删除后缀 `'cd'` ，并将它添加到 `s` 的开头，得到 `s = 'cdab'` 。

给你一个整数 `k` ，请你返回 **恰好** `k` 次操作将 `s` 变为 `t` 的方案数。

由于答案可能很大，返回答案对 `109 + 7` **取余** 后的结果。

**示例 1：**

```
输入：s = "abcd", t = "cdab", k = 2
输出：2
解释：
第一种方案：
第一次操作，选择 index = 3 开始的后缀，得到 s = "dabc" 。
第二次操作，选择 index = 3 开始的后缀，得到 s = "cdab" 。

第二种方案：
第一次操作，选择 index = 1 开始的后缀，得到 s = "bcda" 。
第二次操作，选择 index = 1 开始的后缀，得到 s = "cdab" 。
```

**示例 2：**

```
输入：s = "ababab", t = "ababab", k = 1
输出：2
解释：
第一种方案：
选择 index = 2 开始的后缀，得到 s = "ababab" 。

第二种方案：
选择 index = 4 开始的后缀，得到 s = "ababab" 。
```

**提示：**

- `2 <= s.length <= 5 * 105`
- `1 <= k <= 1015`
- `s.length == t.length`
- `s` 和 `t` 都只包含小写英文字母。

## English Statement

You are given two strings `s` and `t` of equal length `n`. You can perform the following operation on the string `s`:

- Remove a **suffix** of `s` of length `l` where `0 < l < n` and append it at the start of `s`.  
   For example, let `s = 'abcd'` then in one operation you can remove the suffix `'cd'` and append it in front of `s` making `s = 'cdab'`.

You are also given an integer `k`. Return *the number of ways in which* `s` *can be transformed into* `t` *in **exactly*** `k` *operations.*

Since the answer can be large, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: s = "abcd", t = "cdab", k = 2
Output: 2
Explanation: 
First way:
In first operation, choose suffix from index = 3, so resulting s = "dabc".
In second operation, choose suffix from index = 3, so resulting s = "cdab".

Second way:
In first operation, choose suffix from index = 1, so resulting s = "bcda".
In second operation, choose suffix from index = 1, so resulting s = "cdab".
```

**Example 2:**

```
Input: s = "ababab", t = "ababab", k = 1
Output: 2
Explanation: 
First way:
Choose suffix from index = 2, so resulting s = "ababab".

Second way:
Choose suffix from index = 4, so resulting s = "ababab".
```

**Constraints:**

- `2 <= s.length <= 5 * 105`
- `1 <= k <= 1015`
- `s.length == t.length`
- `s` and `t` consist of only lowercase English alphabets.

## Hints

- String `t` can be only constructed if it is a rotated version of string `s`.
- Use KMP algorithm or Z algorithm to find the number of indices from where `s` is equal to `t`.
- Use Dynamic Programming to count the number of ways.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numberOfWays(self, s: str, t: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfWays(string s, string t, long long k) {
        
    }
};
```
