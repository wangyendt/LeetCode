---
id: "3461"
slug: "check-if-digits-are-equal-in-string-after-operations-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","string","combinatorics","number-theory","simulation"]
ac_rate: 77.37161649380218
likes: 17
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-if-digits-are-equal-in-string-after-operations-i/"
leetcode_com_url: "https://leetcode.com/problems/check-if-digits-are-equal-in-string-after-operations-i/"
---

# 3461. 判断操作后字符串中的数字是否相等 I / Check If Digits Are Equal in String After Operations I

## 中文题目

给你一个由数字组成的字符串 `s` 。重复执行以下操作，直到字符串恰好包含 **两个** 数字：

- 从第一个数字开始，对于 `s` 中的每一对连续数字，计算这两个数字的和 **模** 10。
- 用计算得到的新数字依次替换 `s` 的每一个字符，并保持原本的顺序。

如果 `s` 最后剩下的两个数字 **相同** ，返回 `true` 。否则，返回 `false`。

**示例 1：**

**输入：** s = "3902"

**输出：** true

**解释：**

- 一开始，`s = "3902"`
- 第一次操作：

  - `(s[0] + s[1]) % 10 = (3 + 9) % 10 = 2`
  - `(s[1] + s[2]) % 10 = (9 + 0) % 10 = 9`
  - `(s[2] + s[3]) % 10 = (0 + 2) % 10 = 2`
  - `s` 变为 `"292"`
- 第二次操作：

  - `(s[0] + s[1]) % 10 = (2 + 9) % 10 = 1`
  - `(s[1] + s[2]) % 10 = (9 + 2) % 10 = 1`
  - `s` 变为 `"11"`
- 由于 `"11"` 中的数字相同，输出为 `true`。

**示例 2：**

**输入：** s = "34789"

**输出：** false

**解释：**

- 一开始，`s = "34789"`。
- 第一次操作后，`s = "7157"`。
- 第二次操作后，`s = "862"`。
- 第三次操作后，`s = "48"`。
- 由于 `'4' != '8'`，输出为 `false`。

**提示：**

- `3 <= s.length <= 100`
- `s` 仅由数字组成。

## English Statement

You are given a string `s` consisting of digits. Perform the following operation repeatedly until the string has **exactly** two digits:

- For each pair of consecutive digits in `s`, starting from the first digit, calculate a new digit as the sum of the two digits **modulo** 10.
- Replace `s` with the sequence of newly calculated digits, *maintaining the order* in which they are computed.

Return `true` if the final two digits in `s` are the **same**; otherwise, return `false`.

**Example 1:**

**Input:** s = "3902"

**Output:** true

**Explanation:**

- Initially, `s = "3902"`
- First operation:

  - `(s[0] + s[1]) % 10 = (3 + 9) % 10 = 2`
  - `(s[1] + s[2]) % 10 = (9 + 0) % 10 = 9`
  - `(s[2] + s[3]) % 10 = (0 + 2) % 10 = 2`
  - `s` becomes `"292"`
- Second operation:

  - `(s[0] + s[1]) % 10 = (2 + 9) % 10 = 1`
  - `(s[1] + s[2]) % 10 = (9 + 2) % 10 = 1`
  - `s` becomes `"11"`
- Since the digits in `"11"` are the same, the output is `true`.

**Example 2:**

**Input:** s = "34789"

**Output:** false

**Explanation:**

- Initially, `s = "34789"`.
- After the first operation, `s = "7157"`.
- After the second operation, `s = "862"`.
- After the third operation, `s = "48"`.
- Since `'4' != '8'`, the output is `false`.

**Constraints:**

- `3 <= s.length <= 100`
- `s` consists of only digits.

## Hints

- Simulate the operations as described.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def hasSameDigits(self, s: str) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool hasSameDigits(string s) {
        
    }
};
```
