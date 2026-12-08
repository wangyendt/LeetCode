---
id: "3258"
slug: "count-substrings-that-satisfy-k-constraint-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["string","sliding-window"]
ac_rate: 82.71647973097664
likes: 78
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-substrings-that-satisfy-k-constraint-i/"
leetcode_com_url: "https://leetcode.com/problems/count-substrings-that-satisfy-k-constraint-i/"
---

# 3258. 统计满足 K 约束的子字符串数量 I / Count Substrings That Satisfy K-Constraint I

## 中文题目

给你一个 **二进制** 字符串 `s` 和一个整数 `k`。

如果一个 **二进制字符串** 满足以下任一条件，则认为该字符串满足 **k 约束**：

- 字符串中 `0` 的数量最多为 `k`。
- 字符串中 `1` 的数量最多为 `k`。

返回一个整数，表示 `s` 的所有满足 **k 约束** 的子字符串的数量。

**示例 1：**

**输入：**s = "10101", k = 1

**输出：**12

**解释：**

`s` 的所有子字符串中，除了 `"1010"`、`"10101"` 和 `"0101"` 外，其余子字符串都满足 k 约束。

**示例 2：**

**输入：**s = "1010101", k = 2

**输出：**25

**解释：**

`s` 的所有子字符串中，除了长度大于 5 的子字符串外，其余子字符串都满足 k 约束。

**示例 3：**

**输入：**s = "11111", k = 1

**输出：**15

**解释：**

`s` 的所有子字符串都满足 k 约束。

**提示：**

- `1 <= s.length <= 50`
- `1 <= k <= s.length`
- `s[i]` 是 `'0'` 或 `'1'`。

## English Statement

You are given a **binary** string `s` and an integer `k`.

A **binary string** satisfies the **k-constraint** if **either** of the following conditions holds:

- The number of `0`'s in the string is at most `k`.
- The number of `1`'s in the string is at most `k`.

Return an integer denoting the number of substrings of `s` that satisfy the **k-constraint**.

**Example 1:**

**Input:** s = "10101", k = 1

**Output:** 12

**Explanation:**

Every substring of `s` except the substrings `"1010"`, `"10101"`, and `"0101"` satisfies the k-constraint.

**Example 2:**

**Input:** s = "1010101", k = 2

**Output:** 25

**Explanation:**

Every substring of `s` except the substrings with a length greater than 5 satisfies the k-constraint.

**Example 3:**

**Input:** s = "11111", k = 1

**Output:** 15

**Explanation:**

All substrings of `s` satisfy the k-constraint.

**Constraints:**

- ` 1 <= s.length <= 50  `
- `1 <= k <= s.length`
- `s[i]` is either `'0'` or `'1'`.

## Hints

- Using a brute force approach, check each index until a substring satisfying the k-constraint is found, then increment.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countKConstraintSubstrings(self, s: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countKConstraintSubstrings(string s, int k) {
        
    }
};
```
