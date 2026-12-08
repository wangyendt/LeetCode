---
id: "3750"
slug: "minimum-number-of-flips-to-reverse-binary-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","math","two-pointers","string"]
ac_rate: 81.0718954248366
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-flips-to-reverse-binary-string/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-flips-to-reverse-binary-string/"
---

# 3750. 最少翻转次数得到反转二进制字符串 / Minimum Number of Flips to Reverse Binary String

## 中文题目

给你一个 **正** 整数 `n`。

令 `s` 为 `n` 的 **二进制表示**（不含前导零）。

二进制字符串 `s` 的 **反转** 是指将 `s` 中的字符按相反顺序排列得到的字符串。

你可以翻转 `s` 中的任意一位（将 `0 → 1` 或 `1 → 0`）。每次翻转 **仅** 影响一位。

请返回使 `s` 等于其原始形式的反转所需的 **最少** 翻转次数。

**示例 1：**

**输入：** n = 7

**输出：** 0

**解释：**

7 的二进制表示为 `"111"`。其反转也是 `"111"`，两者相同。因此，不需要翻转。

**示例 2：**

**输入：** n = 10

**输出：** 4

**解释：**

10 的二进制表示为 `"1010"`。其反转为 `"0101"`。必须翻转所有四位才能使它们相等。因此，所需的最少翻转次数为 4。

**提示：**

- `1 <= n <= 109`

## English Statement

You are given a **positive** integer `n`.

Let `s` be the **binary representation** of `n` without leading zeros.

The **reverse** of a binary string `s` is obtained by writing the characters of `s` in the opposite order.

You may flip any bit in `s` (change `0 → 1` or `1 → 0`). Each flip affects **exactly** one bit.

Return the **minimum** number of flips required to make `s` equal to the reverse of its original form.

**Example 1:**

**Input:** n = 7

**Output:** 0

**Explanation:**

The binary representation of 7 is `"111"`. Its reverse is also `"111"`, which is the same. Hence, no flips are needed.

**Example 2:**

**Input:** n = 10

**Output:** 4

**Explanation:**

The binary representation of 10 is `"1010"`. Its reverse is `"0101"`. All four bits must be flipped to make them equal. Thus, the minimum number of flips required is 4.

**Constraints:**

- `1 <= n <= 109`

## Hints

- Generate the reverse of the binary string and use two pointers from the ends to determine where flips are needed.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumFlips(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumFlips(int n) {
        
    }
};
```
