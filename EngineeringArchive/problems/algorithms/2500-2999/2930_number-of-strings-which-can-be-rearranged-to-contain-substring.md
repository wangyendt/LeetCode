---
id: "2930"
slug: "number-of-strings-which-can-be-rearranged-to-contain-substring"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","dynamic-programming","combinatorics"]
ac_rate: 64.28287644020659
likes: 22
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/number-of-strings-which-can-be-rearranged-to-contain-substring/"
leetcode_com_url: "https://leetcode.com/problems/number-of-strings-which-can-be-rearranged-to-contain-substring/"
---

# 2930. 重新排列后包含指定子字符串的字符串数目 / Number of Strings Which Can Be Rearranged to Contain Substring

## 中文题目

给你一个整数 `n` 。

如果一个字符串 `s` 只包含小写英文字母，**且** 将 `s` 的字符重新排列后，新字符串包含 **子字符串** `"leet"` ，那么我们称字符串 `s` 是一个 **好** 字符串。

比方说：

- 字符串 `"lteer"` 是好字符串，因为重新排列后可以得到 `"leetr"` 。
- `"letl"` 不是好字符串，因为无法重新排列并得到子字符串 `"leet"` 。

请你返回长度为 `n` 的好字符串 **总** 数目。

由于答案可能很大，将答案对 `109 + 7` **取余** 后返回。

**子字符串** 是一个字符串中一段连续的字符序列。

**示例 1：**

```
输入：n = 4
输出：12
解释：总共有 12 个字符串重新排列后包含子字符串 "leet" ："eelt" ，"eetl" ，"elet" ，"elte" ，"etel" ，"etle" ，"leet" ，"lete" ，"ltee" ，"teel" ，"tele" 和 "tlee" 。
```

**示例 2：**

```
输入：n = 10
输出：83943898
解释：长度为 10 的字符串重新排列后包含子字符串 "leet" 的方案数为 526083947580 。所以答案为 526083947580 % (109 + 7) = 83943898 。
```

**提示：**

- `1 <= n <= 105`

## English Statement

You are given an integer `n`.

A string `s` is called **good** if it contains only lowercase English characters **and** it is possible to rearrange the characters of `s` such that the new string contains `"leet"` as a **substring**.

For example:

- The string `"lteer"` is good because we can rearrange it to form `"leetr"` .
- `"letl"` is not good because we cannot rearrange it to contain `"leet"` as a substring.

Return *the **total** number of good strings of length* `n`.

Since the answer may be large, return it **modulo** `109 + 7`.

A **substring** is a contiguous sequence of characters within a string.

**Example 1:**

```
Input: n = 4
Output: 12
Explanation: The 12 strings which can be rearranged to have "leet" as a substring are: "eelt", "eetl", "elet", "elte", "etel", "etle", "leet", "lete", "ltee", "teel", "tele", and "tlee".
```

**Example 2:**

```
Input: n = 10
Output: 83943898
Explanation: The number of strings with length 10 which can be rearranged to have "leet" as a substring is 526083947580. Hence the answer is 526083947580 % (109 + 7) = 83943898.
```

**Constraints:**

- `1 <= n <= 105`

## Hints

- A good string must contain at least one `l`, one `t`, and two `e`.
- Divide the problem into subproblems and use Dynamic Programming.

## Similar Questions

- [统计元音字母序列的数目](https://leetcode.cn/problems/count-vowels-permutation/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def stringCount(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int stringCount(int n) {
        
    }
};
```
