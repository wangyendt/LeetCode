---
id: "3922"
slug: "minimum-flips-to-make-binary-string-coherent"
difficulty: "Medium"
category: "Algorithms"
tags: ["string"]
ac_rate: 31.04935313847628
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-flips-to-make-binary-string-coherent/"
leetcode_com_url: "https://leetcode.com/problems/minimum-flips-to-make-binary-string-coherent/"
---

# 3922. 使二进制字符串连贯的最少翻转次数 / Minimum Flips to Make Binary String Coherent

## 中文题目

给你一个二进制字符串 `s`。

如果一个字符串 **不** 包含 `"011"` 或 `"110"` 作为 **子序列**，则认为该字符串是 **连贯的** 。

在一次操作中，你可以 **翻转**  `s` 中的任意字符（`'0'` 变为 `'1'`，或 `'1'` 变为 `'0'`）。

返回一个整数，表示使 `s` 连贯所需的 **最少** 操作次数。

**示例 1：**

**输入：** s = "1010"

**输出：** 1

**解释：**

翻转 `s[0]` 得到 `"0010"`，它不包含 `"011"` 或 `"110"` 子序列。

**示例 2：**

**输入：** s = "0110"

**输出：** 1

**解释：**

翻转 `s[1]` 得到 `"0010"`，移除了所有禁止的子序列 `"011"` 和 `"110"`。

**示例 3：**

**输入：** s = "1000"

**输出：** 0

**解释：**

该字符串已经不包含 `"011"` 或 `"110"` 子序列，因此不需要翻转。

**提示：**

- `1 <= s.length <= 105`
- `s[i]` 是 `'0'` 或 `'1'`。

## English Statement

You are given a binary string `s`.

A string is considered **coherent** if it does **not** contain `"011"` or `"110"` as subsequences.

In one operation, you can **flip** any character in `s` (`'0'` to `'1'` or `'1'` to `'0'`).

Return an integer denoting the **minimum** number of operations required to make `s` coherent.

**Example 1:**

**Input:** s = "1010"

**Output:** 1

**Explanation:**

Flip `s[0]` to get `"0010"`, which contains no `"011"` or `"110"` subsequences.

**Example 2:**

**Input:** s = "0110"

**Output:** 1

**Explanation:**

Flip `s[1]` to get `"0010"`, removing all forbidden subsequences `"011"` and `"110"`.

**Example 3:**

**Input:** s = "1000"

**Output:** 0

**Explanation:**

The string already has no `"011"` or `"110"` subsequences, so no flips are needed.

**Constraints:**

- `1 <= s.length <= 105`
- `s[i]` is either `'0'` or `'1'`.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minFlips(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minFlips(string s) {
        
    }
};
```
