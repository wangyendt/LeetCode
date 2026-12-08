---
id: "3941"
slug: "password-strength"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","string"]
ac_rate: 80.67465321563682
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/password-strength/"
leetcode_com_url: "https://leetcode.com/problems/password-strength/"
---

# 3941. 密码强度 / Password Strength

## 中文题目

给你一个字符串 `password`。

密码的 **强度** 按照以下规则计算：

- 每个不同的小写字母（`'a'` 到 `'z'`）计 1 分。
- 每个不同的大写字母（`'A'` 到 `'Z'`）计 2 分。
- 每个不同的数字（`'0'` 到 `'9'`）计 3 分。
- 每个来自集合 `"!@#$"` 的不同特殊字符计 5 分。

每个字符最多只贡献一次分数，即使它出现多次也是如此。

返回一个整数，表示该密码的强度。

**示例 1：**

**输入：** password = "aA1!"

**输出：** 11

**解释：**

- 不同的字符为 `'a'`、`'A'`、`'1'` 和 `'!'`。
- 因此，`strength = 1 + 2 + 3 + 5 = 11`。

**示例 2：**

**输入：** password = "bbB11#"

**输出：** 11

**解释：**

- 不同的字符为 `'b'`、`'B'`、`'1'` 和 `'#'`。
- 因此，`strength = 1 + 2 + 3 + 5 = 11`。

**提示：**

- `1 <= password.length <= 105`
- `password` 由大小写英文字母、数字以及来自 `"!@#$"` 的特殊字符组成。

## English Statement

You are given a string `password`.

The **strength** of the password is calculated based on the following rules:

- 1 point for each distinct lowercase letter (`'a'` to `'z'`).
- 2 points for each distinct uppercase letter (`'A'` to `'Z'`).
- 3 points for each distinct digit (`'0'` to `'9'`).
- 5 points for each distinct special character from the set `"!@#$"`.

Each character contributes **at most** once, even if it appears multiple times.

Return an integer denoting the strength of the password.

**Example 1:**

**Input:** password = "aA1!"

**Output:** 11

**Explanation:**

- The distinct characters are `'a'`, `'A'`, `'1'` and `'!'`.
- Thus, the `strength = 1 + 2 + 3 + 5 = 11`.

**Example 2:**

**Input:** password = "bbB11#"

**Output:** 11

**Explanation:**

- The distinct characters are `'b'`, `'B'`, `'1'` and `'#'`.
- Thus, the `strength = 1 + 2 + 3 + 5 = 11`.​​​​​​​

**Constraints:**

- `1 <= password.length <= 105`
- `password` consists of lowercase and uppercase English letters, digits, and special characters from `"!@#$"`.

## Hints

- Remove duplicates from the string.
- Now you can sum up the corresponding points of each character.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def passwordStrength(self, password: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int passwordStrength(string password) {
        
    }
};
```
