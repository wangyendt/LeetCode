---
id: "3908"
slug: "valid-digit-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 79.26136363636364
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/valid-digit-number/"
leetcode_com_url: "https://leetcode.com/problems/valid-digit-number/"
---

# 3908. 有效数字整数 / Valid Digit Number

## 中文题目

给你一个整数 `n` 和一个数字 `x`。

如果一个数字满足以下条件，则认为它是 **有效** 的：

- 它包含 **至少一个** 数字 `x`，并且
- 它 **不以** 数字 `x` 开头。

如果 `n` 是 **有效** 的，请返回 `true`，否则返回 `false`。

**示例 1：**

**输入：** n = 101, x = 0

**输出：** true

**解释：**

该数字在下标 1 处包含数字 0。它不以 0 开头，因此满足两个条件。所以，答案是 `true`。

**示例 2：**

**输入：** n = 232, x = 2

**输出：** false

**解释：**

该数字以 2 开头，违反了条件。所以，答案是 `false`。

**示例 3：**

**输入：** n = 5, x = 1

**输出：** false

**解释：**

该数字不包含数字 1。所以，答案是 `false`。

**提示：**

- `0 <= n <= 105`
- `0 <= x <= 9`

## English Statement

You are given an integer `n` and a digit `x`.

A number is considered **valid** if:

- It contains **at least one** occurrence of digit `x`, and
- It **does not start** with digit `x`.

Return `true` if `n` is **valid**, otherwise return `false`.

**Example 1:**

**Input:** n = 101, x = 0

**Output:** true

**Explanation:**

The number contains digit 0 at index 1. It does not start with 0, so it satisfies both conditions. Thus, the answer is `true`​​​​​​​.

**Example 2:**

**Input:** n = 232, x = 2

**Output:** false

**Explanation:**

The number starts with 2, which violates the condition. Thus, the answer is `false`.

**Example 3:**

**Input:** n = 5, x = 1

**Output:** false

**Explanation:**

The number does not contain digit 1. Thus, the answer is `false`.

**Constraints:**

- `0 <= n <= 105​​​​​​​`
- `0 <= x <= 9`

## Hints

- Perform the checks as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def validDigit(self, n: int, x: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool validDigit(int n, int x) {
        
    }
};
```
