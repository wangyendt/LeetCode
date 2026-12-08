---
id: "1071"
slug: "greatest-common-divisor-of-strings"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","string","greatest-common-divisor","euclidean-algorithm"]
ac_rate: 59.83404634675135
likes: 496
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/greatest-common-divisor-of-strings/"
leetcode_com_url: "https://leetcode.com/problems/greatest-common-divisor-of-strings/"
---

# 1071. 字符串的最大公因子 / Greatest Common Divisor of Strings

## 中文题目

对于字符串 `s` 和 `t`，只有在 `s = t + t + t + ... + t + t`（`t` 自身连接 1 次或多次）时，我们才认定 “`t` 能除尽 `s`”。

给定两个字符串 `str1` 和 `str2` 。返回 *最长字符串 `x`，要求满足 `x` 能除尽 `str1` 且 `x` 能除尽 `str2`* 。

**示例 1：**

**输入：**str1 = "ABCABC", str2 = "ABC"

**输出：**"ABC"

**示例 2：**

**输入：**str1 = "ABABAB", str2 = "ABAB"

**输出：**"AB"

**示例 3：**

**输入：**str1 = "LEET", str2 = "CODE"

**输出：**""

**示例 4：**

**输入：**str1 = "AAAAAB", str2 = "AAA"

**输出：**""

**提示：**

- `1 <= str1.length, str2.length <= 1000`
- `str1` 和 `str2` 由大写英文字母组成

## English Statement

For two strings `s` and `t`, we say "`t` divides `s`" if and only if `s = t + t + t + ... + t + t` (i.e., `t` is concatenated with itself one or more times).

Given two strings `str1` and `str2`, return *the largest string* `x` *such that* `x` *divides both* `str1` *and* `str2`.

**Example 1:**

**Input:** str1 = "ABCABC", str2 = "ABC"

**Output:** "ABC"

**Example 2:**

**Input:** str1 = "ABABAB", str2 = "ABAB"

**Output:** "AB"

**Example 3:**

**Input:** str1 = "LEET", str2 = "CODE"

**Output:** ""

**Example 4:**

**Input:** str1 = "AAAAAB", str2 = "AAA"

**Output:** ""​​​​​​​

**Constraints:**

- `1 <= str1.length, str2.length <= 1000`
- `str1` and `str2` consist of English uppercase letters.

## Hints

- The greatest common divisor must be a prefix of each string, so we can try all prefixes.

## Similar Questions

- [找出数组的最大公约数](https://leetcode.cn/problems/find-greatest-common-divisor-of-array/) (Easy)
- [最小偶倍数](https://leetcode.cn/problems/smallest-even-multiple/) (Easy)
- [数组的最大因子得分](https://leetcode.cn/problems/find-the-maximum-factor-score-of-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string gcdOfStrings(string str1, string str2) {
        
    }
};
```
