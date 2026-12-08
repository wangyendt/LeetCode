---
id: "1081"
slug: "smallest-subsequence-of-distinct-characters"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","string","monotonic-stack"]
ac_rate: 61.56192713107241
likes: 249
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/smallest-subsequence-of-distinct-characters/"
leetcode_com_url: "https://leetcode.com/problems/smallest-subsequence-of-distinct-characters/"
---

# 1081. 不同字符的最小子序列 / Smallest Subsequence of Distinct Characters

## 中文题目

返回 `s` 字典序最小的子序列，该子序列包含 `s` 的所有不同字符，且只包含一次。

**示例 1：**

```
输入：s = "bcabc"
输出："abc"
```

**示例 2：**

```
输入：s = "cbacdcbc"
输出："acdb"
```

**提示：**

- `1 <= s.length <= 1000`
- `s` 由小写英文字母组成

**注意：**该题与 316 [https://leetcode.cn/problems/remove-duplicate-letters/](https://leetcode.cn/problems/remove-duplicate-letters/) 相同

## English Statement

Given a string `s`, return *the* *lexicographically smallest* *subsequence* *of* `s` *that contains all the distinct characters of* `s` *exactly once*.

**Example 1:**

```
Input: s = "bcabc"
Output: "abc"
```

**Example 2:**

```
Input: s = "cbacdcbc"
Output: "acdb"
```

**Constraints:**

- `1 <= s.length <= 1000`
- `s` consists of lowercase English letters.

**Note:** This question is the same as 316: [https://leetcode.com/problems/remove-duplicate-letters/](https://leetcode.com/problems/remove-duplicate-letters/)

## Hints

- Greedily try to add one missing character. How to check if adding some character will not cause problems ? Use bit-masks to check whether you will be able to complete the sub-sequence if you add the character at some index i.

## Similar Questions

- [找出最具竞争力的子序列](https://leetcode.cn/problems/find-the-most-competitive-subsequence/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def smallestSubsequence(self, s: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string smallestSubsequence(string s) {
        
    }
};
```
