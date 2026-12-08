---
id: "3234"
slug: "count-the-number-of-substrings-with-dominant-ones"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","enumeration"]
ac_rate: 38.6864374475871
likes: 42
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-the-number-of-substrings-with-dominant-ones/"
leetcode_com_url: "https://leetcode.com/problems/count-the-number-of-substrings-with-dominant-ones/"
---

# 3234. 统计 1 显著的字符串的数量 / Count the Number of Substrings With Dominant Ones

## 中文题目

给你一个二进制字符串 `s`。

请你统计并返回其中 **1 显著**  的 子字符串 的数量。

如果字符串中 1 的数量 **大于或等于** 0 的数量的 **平方**，则认为该字符串是一个 **1 显著** 的字符串 。

**示例 1：**

**输入：**s = "00011"

**输出：**5

**解释：**

1 显著的子字符串如下表所示。

| i | j | s\[i..j\] | 0 的数量 | 1 的数量 |
| --- | --- | --- | --- | --- |
| 3 | 3 | 1 | 0 | 1 |
| 4 | 4 | 1 | 0 | 1 |
| 2 | 3 | 01 | 1 | 1 |
| 3 | 4 | 11 | 0 | 2 |
| 2 | 4 | 011 | 1 | 2 |

**示例 2：**

**输入：**s = "101101"

**输出：**16

**解释：**

1 不显著的子字符串如下表所示。

总共有 21 个子字符串，其中 5 个是 1 不显著字符串，因此有 16 个 1 显著子字符串。

| i | j | s\[i..j\] | 0 的数量 | 1 的数量 |
| --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 0 |
| 4 | 4 | 0 | 1 | 0 |
| 1 | 4 | 0110 | 2 | 2 |
| 0 | 4 | 10110 | 2 | 3 |
| 1 | 5 | 01101 | 2 | 3 |

**提示：**

- `1 <= s.length <= 4 * 104`
- `s` 仅包含字符 `'0'` 和 `'1'`。

## English Statement

You are given a binary string `s`.

Return the number of substrings with **dominant** ones.

A string has **dominant** ones if the number of ones in the string is **greater than or equal to** the **square** of the number of zeros in the string.

**Example 1:**

**Input:** s = "00011"

**Output:** 5

**Explanation:**

The substrings with dominant ones are shown in the table below.

| i | j | s\[i..j\] | Number of Zeros | Number of Ones |
| --- | --- | --- | --- | --- |
| 3 | 3 | 1 | 0 | 1 |
| 4 | 4 | 1 | 0 | 1 |
| 2 | 3 | 01 | 1 | 1 |
| 3 | 4 | 11 | 0 | 2 |
| 2 | 4 | 011 | 1 | 2 |

**Example 2:**

**Input:** s = "101101"

**Output:** 16

**Explanation:**

The substrings with **non-dominant** ones are shown in the table below.

Since there are 21 substrings total and 5 of them have non-dominant ones, it follows that there are 16 substrings with dominant ones.

| i | j | s\[i..j\] | Number of Zeros | Number of Ones |
| --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 0 |
| 4 | 4 | 0 | 1 | 0 |
| 1 | 4 | 0110 | 2 | 2 |
| 0 | 4 | 10110 | 2 | 3 |
| 1 | 5 | 01101 | 2 | 3 |

**Constraints:**

- `1 <= s.length <= 4 * 104`
- `s` consists only of characters `'0'` and `'1'`.

## Hints

- Let us fix the starting index `l` of the substring and count the number of indices `r` such that `l <= r` and the substring `s[l..r]` has dominant ones.
- A substring with dominant ones has at most `sqrt(n)` zeros.
- We cannot iterate over every `r` and check if the `s[l..r]` has dominant ones. Instead, we iterate over the next `sqrt(n)` zeros to the left of `l` and count the number of substrings with dominant ones where the current zero is the rightmost zero of the substring.

## Similar Questions

- [计数二进制子串](https://leetcode.cn/problems/count-binary-substrings/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfSubstrings(string s) {
        
    }
};
```
