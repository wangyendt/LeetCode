---
id: "4092"
slug: "binary-digit-score"
difficulty: "Easy"
category: "Algorithms"
tags: []
ac_rate: 78.72433377020533
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/binary-digit-score/"
leetcode_com_url: "https://leetcode.com/problems/binary-digit-score/"
---

# 4092. 二进制位得分 / Binary Digit Score

## 中文题目

给你两个整数 `a` 和 `b`。

设 `s1` 和 `s2` 分别为 `a` 和 `b` 的二进制表示中**置位**的数量。

这两个整数的**得分**定义如下：

- 如果 `s1 >= s2`，则得分为 `s1 * s2`。
- 否则，得分为 `s2 / s1`，其中除法采用整数除法。

返回一个整数，表示 `a` 和 `b` 的得分。

**置位**是指数的二进制表示中值为 1 的位。

**示例 1：**

**输入：** a = 14, b = 6

**输出：** 6

**解释：**

- `a = 14` 的二进制表示为 `"1110"`，因此 `s1 = 3`。
- `b = 6` 的二进制表示为 `"110"`，因此 `s2 = 2`。
- 由于 `s1 > s2`，`a` 和 `b` 的得分为 `s1 * s2 = 3 * 2 = 6`。

**示例 2：**

**输入：** a = 5, b = 15

**输出：** 2

**解释：**

- `a = 5` 的二进制表示为 `"101"`，因此 `s1 = 2`。
- `b = 15` 的二进制表示为 `"1111"`，因此 `s2 = 4`。
- 由于 `s1 < s2`，`a` 和 `b` 的得分为 `s2 / s1 = 4 / 2 = 2`。

**示例 3：**

**输入：** a = 10, b = 12

**输出：** 4

**解释：**

- `a = 10` 的二进制表示为 `"1010"`，因此 `s1 = 2`。
- `b = 12` 的二进制表示为 `"1100"`，因此 `s2 = 2`。
- 由于 `s1 == s2`，`a` 和 `b` 的得分为 `s1 * s2 = 2 * 2 = 4`。

**提示：**

- `1 <= a, b <= 100`

## English Statement

You are given two integers `a` and `b`.

Let `s1` and `s2` be the number of **set bits** in the binary representations of `a` and `b`, respectively.

The **score** of these integers is defined as follows:

- If `s1 >= s2`, the score is `s1 * s2`.
- Otherwise, the score is `s2 / s1` using integer division.

Return an integer representing the score of `a` and `b`.

**Example 1:**

**Input:** a = 14, b = 6

**Output:** 6

**Explanation:**

- The binary representation of `a = 14` is `"1110"`, so `s1 = 3`.
- The binary representation of `b = 6` is `"110"`, so `s2 = 2`.
- Since `s1 > s2`, the score of `a` and `b` is `s1 * s2 = 3 * 2 = 6`.

**Example 2:**

**Input:** a = 5, b = 15

**Output:** 2

**Explanation:**

- The binary representation of `a = 5` is `"101"`, so `s1 = 2`.
- The binary representation of `b = 15` is `"1111"`, so `s2 = 4`.
- Since `s1 < s2`, the score of `a` and `b` is `s2 / s1 = 4 / 2 = 2`.

**Example 3:**

**Input:** a = 10, b = 12

**Output:** 4

**Explanation:**

- The binary representation of `a = 10` is `"1010"`, so `s1 = 2`.
- The binary representation of `b = 12` is `"1100"`, so `s2 = 2`.
- Since `s1 == s2`, the score of `a` and `b` is `s1 * s2 = 2 * 2 = 4`.

**Constraints:**

- `1 <= a, b <= 100`

## Hints

- Count the set bits of both integers, then apply the appropriate case from the score definition. You can count set bits using a built-in operation or by examining the bits individually.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def calculateScore(self, a: int, b: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int calculateScore(int a, int b) {
        
    }
};
```
