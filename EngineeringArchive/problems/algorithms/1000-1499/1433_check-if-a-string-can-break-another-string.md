---
id: "1433"
slug: "check-if-a-string-can-break-another-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","string","sorting"]
ac_rate: 67.63909467123078
likes: 39
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-a-string-can-break-another-string/"
leetcode_com_url: "https://leetcode.com/problems/check-if-a-string-can-break-another-string/"
---

# 1433. 检查一个字符串是否可以打破另一个字符串 / Check If a String Can Break Another String

## 中文题目

给你两个字符串 `s1` 和 `s2` ，它们长度相等，请你检查是否存在一个 `s1` 的排列可以打破 `s2` 的一个排列，或者是否存在一个 `s2` 的排列可以打破 `s1` 的一个排列。

字符串 `x` 可以打破字符串 `y` （两者长度都为 `n` ）需满足对于所有 `i`（在 `0` 到 `n - 1` 之间）都有 `x[i] >= y[i]`（字典序意义下的顺序）。

**示例 1：**

```
输入：s1 = "abc", s2 = "xya"
输出：true
解释："ayx" 是 s2="xya" 的一个排列，"abc" 是字符串 s1="abc" 的一个排列，且 "ayx" 可以打破 "abc" 。
```

**示例 2：**

```
输入：s1 = "abe", s2 = "acd"
输出：false 
解释：s1="abe" 的所有排列包括："abe"，"aeb"，"bae"，"bea"，"eab" 和 "eba" ，s2="acd" 的所有排列包括："acd"，"adc"，"cad"，"cda"，"dac" 和 "dca"。然而没有任何 s1 的排列可以打破 s2 的排列。也没有 s2 的排列能打破 s1 的排列。
```

**示例 3：**

```
输入：s1 = "leetcodee", s2 = "interview"
输出：true
```

**提示：**

- `s1.length == n`
- `s2.length == n`
- `1 <= n <= 10^5`
- 所有字符串都只包含小写英文字母。

## English Statement

Given two strings: `s1` and `s2` with the same size, check if some permutation of string `s1` can break some permutation of string `s2` or vice-versa. In other words `s2` can break `s1` or vice-versa.

A string `x` can break string `y` (both of size `n`) if `x[i] >= y[i]` (in alphabetical order) for all `i` between `0` and `n-1`.

**Example 1:**

```
Input: s1 = "abc", s2 = "xya"
Output: true
Explanation: "ayx" is a permutation of s2="xya" which can break to string "abc" which is a permutation of s1="abc".
```

**Example 2:**

```
Input: s1 = "abe", s2 = "acd"
Output: false 
Explanation: All permutations for s1="abe" are: "abe", "aeb", "bae", "bea", "eab" and "eba" and all permutation for s2="acd" are: "acd", "adc", "cad", "cda", "dac" and "dca". However, there is not any permutation from s1 which can break some permutation from s2 and vice-versa.
```

**Example 3:**

```
Input: s1 = "leetcodee", s2 = "interview"
Output: true
```

**Constraints:**

- `s1.length == n`
- `s2.length == n`
- `1 <= n <= 10^5`
- All strings consist of lowercase English letters.

## Hints

- Sort both strings and then check if one of them can break the other.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def checkIfCanBreak(self, s1: str, s2: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkIfCanBreak(string s1, string s2) {
        
    }
};
```
