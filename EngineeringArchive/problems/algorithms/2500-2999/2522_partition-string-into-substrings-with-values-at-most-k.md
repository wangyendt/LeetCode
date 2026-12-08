---
id: "2522"
slug: "partition-string-into-substrings-with-values-at-most-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string","dynamic-programming"]
ac_rate: 51.56556784127312
likes: 19
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/partition-string-into-substrings-with-values-at-most-k/"
leetcode_com_url: "https://leetcode.com/problems/partition-string-into-substrings-with-values-at-most-k/"
---

# 2522. 将字符串分割成值不超过 K 的子字符串 / Partition String Into Substrings With Values at Most K

## 中文题目

给你一个字符串 `s` ，它每一位都是 `1` 到 `9` 之间的数字组成，同时给你一个整数 `k` 。

如果一个字符串 `s` 的分割满足以下条件，我们称它是一个 **好** 分割：

- `s` 中每个数位 **恰好** 属于一个子字符串。
- 每个子字符串的值都小于等于 `k` 。

请你返回 `s` 所有的 **好** 分割中，子字符串的 **最少** 数目。如果不存在 `s` 的 **好** 分割，返回 `-1` 。

**注意：**

- 一个字符串的 **值** 是这个字符串对应的整数。比方说，`"123"` 的值为 `123` ，`"1"` 的值是 `1` 。
- **子字符串** 是字符串中一段连续的字符序列。

**示例 1：**

```
输入：s = "165462", k = 60
输出：4
解释：我们将字符串分割成子字符串 "16" ，"54" ，"6" 和 "2" 。每个子字符串的值都小于等于 k = 60 。
不存在小于 4 个子字符串的好分割。
```

**示例 2：**

```
输入：s = "238182", k = 5
输出：-1
解释：这个字符串不存在好分割。
```

**提示：**

- `1 <= s.length <= 105`
- `s[i]` 是 `'1'` 到 `'9'` 之间的数字。
- `1 <= k <= 109`

## English Statement

You are given a string `s` consisting of digits from `1` to `9` and an integer `k`.

A partition of a string `s` is called **good** if:

- Each digit of `s` is part of **exactly** one substring.
- The value of each substring is less than or equal to `k`.

Return *the **minimum** number of substrings in a **good** partition of* `s`. If no **good** partition of `s` exists, return `-1`.

**Note** that:

- The **value** of a string is its result when interpreted as an integer. For example, the value of `"123"` is `123` and the value of `"1"` is `1`.
- A **substring** is a contiguous sequence of characters within a string.

**Example 1:**

```
Input: s = "165462", k = 60
Output: 4
Explanation: We can partition the string into substrings "16", "54", "6", and "2". Each substring has a value less than or equal to k = 60.
It can be shown that we cannot partition the string into less than 4 substrings.
```

**Example 2:**

```
Input: s = "238182", k = 5
Output: -1
Explanation: There is no good partition for this string.
```

**Constraints:**

- `1 <= s.length <= 105`
- `s[i]` is a digit from `'1'` to `'9'`.
- `1 <= k <= 109`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumPartition(self, s: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumPartition(string s, int k) {
        
    }
};
```
