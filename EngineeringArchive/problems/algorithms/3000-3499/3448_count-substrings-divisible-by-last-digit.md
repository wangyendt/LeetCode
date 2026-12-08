---
id: "3448"
slug: "count-substrings-divisible-by-last-digit"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming"]
ac_rate: 42.15058511812762
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-substrings-divisible-by-last-digit/"
leetcode_com_url: "https://leetcode.com/problems/count-substrings-divisible-by-last-digit/"
---

# 3448. 统计可以被最后一个数位整除的子字符串数目 / Count Substrings Divisible By Last Digit

## 中文题目

给你一个只包含数字的字符串 `s` 。

请你返回 `s` 的最后一位 **不是** 0 的子字符串中，可以被子字符串最后一位整除的数目。

**子字符串** 是一个字符串里面一段连续 **非空** 的字符序列。

**注意：**子字符串可以有前导 0 。

**示例 1：**

**输入：**s = "12936"

**输出：**11

**解释：**

子字符串 `"29"` ，`"129"` ，`"293"` 和 `"2936"` 不能被它们的最后一位整除，总共有 15 个子字符串，所以答案是 `15 - 4 = 11` 。

**示例 2：**

**输入：**s = "5701283"

**输出：**18

**解释：**

子字符串 `"01"` ，`"12"` ，`"701"` ，`"012"` ，`"128"` ，`"5701"` ，`"7012"` ，`"0128"` ，`"57012"` ，`"70128"` ，`"570128"` 和 `"701283"` 都可以被它们最后一位数字整除。除此以外，所有长度为 1 且不为 0 的子字符串也可以被它们的最后一位整除。有 6 个这样的子字符串，所以答案为 `12 + 6 = 18` 。

**示例 3：**

**输入：**s = "1010101010"

**输出：**25

**解释：**

只有最后一位数字为 `'1'` 的子字符串可以被它们的最后一位整除，总共有 25 个这样的字符串。

**提示：**

- `1 <= s.length <= 105`
- `s` 只包含数字。

## English Statement

You are given a string `s` consisting of digits.

Return the **number** of substrings of `s` **divisible** by their **non-zero** last digit.

**Note**: A substring may contain leading zeros.

**Example 1:**

**Input:** s = "12936"

**Output:** 11

**Explanation:**

Substrings `"29"`, `"129"`, `"293"` and `"2936"` are not divisible by their last digit. There are 15 substrings in total, so the answer is `15 - 4 = 11`.

**Example 2:**

**Input:** s = "5701283"

**Output:** 18

**Explanation:**

Substrings `"01"`, `"12"`, `"701"`, `"012"`, `"128"`, `"5701"`, `"7012"`, `"0128"`, `"57012"`, `"70128"`, `"570128"`, and `"701283"` are all divisible by their last digit. Additionally, all substrings that are just 1 non-zero digit are divisible by themselves. Since there are 6 such digits, the answer is `12 + 6 = 18`.

**Example 3:**

**Input:** s = "1010101010"

**Output:** 25

**Explanation:**

Only substrings that end with digit `'1'` are divisible by their last digit. There are 25 such substrings.

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of digits only.

## Hints

- Let `dp[index][i][j]` be the number of subarrays `s[start...index]` such that `s[start...index] % i == j`.
- For every pair `(i, j)`, add `dp[index - 1][i][j]` to `dp[index][i][(j  * 10 + x)%i)]`.
- You should optimize this solution so that it can fit into the memory limit.
- In order to find `dp[index][i][j]` we use values from `dp[index - 1][i][j]`. Hence, we can keep only `dp[index][i][j]` and `dp[index - 1][i][j]` at every iteration of the loop.

## Similar Questions

- [可整除子串的数量](https://leetcode.cn/problems/number-of-divisible-substrings/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countSubstrings(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countSubstrings(string s) {
        
    }
};
```
