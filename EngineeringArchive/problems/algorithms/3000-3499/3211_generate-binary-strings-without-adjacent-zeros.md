---
id: "3211"
slug: "generate-binary-strings-without-adjacent-zeros"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","string","backtracking"]
ac_rate: 87.98685205958313
likes: 47
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/generate-binary-strings-without-adjacent-zeros/"
leetcode_com_url: "https://leetcode.com/problems/generate-binary-strings-without-adjacent-zeros/"
---

# 3211. 生成不含相邻零的二进制字符串 / Generate Binary Strings Without Adjacent Zeros

## 中文题目

给你一个正整数 `n`。

如果一个二进制字符串 `x` 的所有长度为 2 的子字符串中包含 **至少** 一个 `"1"`，则称 `x` 是一个 **有效** 字符串。

返回所有长度为 `n` 的 **有效** 字符串，可以以任意顺序排列。

**示例 1：**

**输入：** n = 3

**输出：** \["010","011","101","110","111"\]

**解释：**

长度为 3 的有效字符串有：`"010"`、`"011"`、`"101"`、`"110"` 和 `"111"`。

**示例 2：**

**输入：** n = 1

**输出：** \["0","1"\]

**解释：**

长度为 1 的有效字符串有：`"0"` 和 `"1"`。

**提示：**

- `1 <= n <= 18`

## English Statement

You are given a positive integer `n`.

A binary string `x` is **valid** if all substrings of `x` of length 2 contain **at least** one `"1"`.

Return all **valid** strings with length `n`**,** in *any* order.

**Example 1:**

**Input:** n = 3

**Output:** \["010","011","101","110","111"\]

**Explanation:**

The valid strings of length 3 are: `"010"`, `"011"`, `"101"`, `"110"`, and `"111"`.

**Example 2:**

**Input:** n = 1

**Output:** \["0","1"\]

**Explanation:**

The valid strings of length 1 are: `"0"` and `"1"`.

**Constraints:**

- `1 <= n <= 18`

## Hints

- If we have a string `s` of length `x`, we can generate all strings of length `x + 1`.
- If `s` has 0 as the last character, we can only append 1, whereas if the last character is 1, we can append both 0 and 1.
- We can use recursion and backtracking to generate all such strings.

## Similar Questions

- [不含连续1的非负整数](https://leetcode.cn/problems/non-negative-integers-without-consecutive-ones/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def validStrings(self, n: int) -> List[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> validStrings(int n) {
        
    }
};
```
