---
id: "3760"
slug: "maximum-substrings-with-distinct-start"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string"]
ac_rate: 87.92184724689166
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-substrings-with-distinct-start/"
leetcode_com_url: "https://leetcode.com/problems/maximum-substrings-with-distinct-start/"
---

# 3760. 不同首字母的子字符串数目 / Maximum Substrings With Distinct Start

## 中文题目

给你一个由小写英文字母组成的字符串 `s`。

返回一个整数，表示可以将 `s` 划分为子字符串的最大数量，使得每个 **子字符串** 都以一个 **不同** 字符开头（即，任意两个子字符串的首字符不能相同）。

**子字符串** 是字符串中一个连续、**非空**字符序列。

**示例 1：**

**输入：** s = "abab"

**输出：** 2

**解释：**

- 可以将 `"abab"` 划分为 `"a"` 和 `"bab"`。
- 每个子字符串都以不同的字符开头，即 `'a'` 和 `'b'`。因此，答案是 2。

**示例 2：**

**输入：** s = "abcd"

**输出：** 4

**解释：**

- 可以将 `"abcd"` 划分为 `"a"`、`"b"`、`"c"` 和 `"d"`。
- 每个子字符串都以不同的字符开头。因此，答案是 4。

**示例 3：**

**输入：** s = "aaaa"

**输出：** 1

**解释：**

- `"aaaa"` 中的所有字符都是 `'a'`。
- 只有一个子字符串可以以 `'a'` 开头。因此，答案是 1。

**提示：**

- `1 <= s.length <= 105`
- `s` 仅由小写英文字母组成。

## English Statement

You are given a string `s` consisting of lowercase English letters.

Return an integer denoting the **maximum** number of substrings you can split `s` into such that each **substring** starts with a **distinct** character (i.e., no two substrings start with the same character).

**Example 1:**

**Input:** s = "abab"

**Output:** 2

**Explanation:**

- Split `"abab"` into `"a"` and `"bab"`.
- Each substring starts with a distinct character i.e `'a'` and `'b'`. Thus, the answer is 2.

**Example 2:**

**Input:** s = "abcd"

**Output:** 4

**Explanation:**

- Split `"abcd"` into `"a"`, `"b"`, `"c"`, and `"d"`.
- Each substring starts with a distinct character. Thus, the answer is 4.

**Example 3:**

**Input:** s = "aaaa"

**Output:** 1

**Explanation:**

- All characters in `"aaaa"` are `'a'`.
- Only one substring can start with `'a'`. Thus, the answer is 1.

**Constraints:**

- `1 <= s.length <= 105`
- `s` consists of lowercase English letters.

## Hints

- Count the number of distinct characters in `s`

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxDistinct(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxDistinct(string s) {
        
    }
};
```
