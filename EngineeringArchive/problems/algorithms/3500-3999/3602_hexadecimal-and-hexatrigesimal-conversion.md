---
id: "3602"
slug: "hexadecimal-and-hexatrigesimal-conversion"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","string"]
ac_rate: 82.01811125485123
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/hexadecimal-and-hexatrigesimal-conversion/"
leetcode_com_url: "https://leetcode.com/problems/hexadecimal-and-hexatrigesimal-conversion/"
---

# 3602. 十六进制和三十六进制转化 / Hexadecimal and Hexatrigesimal Conversion

## 中文题目

给你一个整数 `n`。

返回 `n2` 的 **十六进制表示** 和 `n3` 的 **三十六进制表示** 拼接成的字符串。

**十六进制** 数定义为使用数字 `0 – 9` 和大写字母 `A - F` 表示 0 到 15 的值。

**三十六进制** 数定义为使用数字 `0 – 9` 和大写字母 `A - Z` 表示 0 到 35 的值。

**示例 1：**

**输入：**n = 13

**输出：** "A91P1"

**解释：**

- `n2 = 13 * 13 = 169`。在十六进制中，它转换为 `(10 * 16) + 9 = 169`，对应于 `"A9"`。
- `n3 = 13 * 13 * 13 = 2197`。在三十六进制中，它转换为 `(1 * 362) + (25 * 36) + 1 = 2197`，对应于 `"1P1"`。
- 连接两个结果得到 `"A9" + "1P1" = "A91P1"`。

**示例 2：**

**输入：**n = 36

**输出：**"5101000"

**解释：**

- `n2 = 36 * 36 = 1296`。在十六进制中，它转换为 `(5 * 162) + (1 * 16) + 0 = 1296`，对应于 `"510"`。
- `n3 = 36 * 36 * 36 = 46656`。在三十六进制中，它转换为 `(1 * 363) + (0 * 362) + (0 * 36) + 0 = 46656`，对应于 `"1000"`。
- 连接两个结果得到 `"510" + "1000" = "5101000"`。

**提示:**

- `1 <= n <= 1000`

## English Statement

You are given an integer `n`.

Return the concatenation of the **hexadecimal** representation of `n2` and the **hexatrigesimal** representation of `n3`.

A **hexadecimal** number is defined as a base-16 numeral system that uses the digits `0 – 9` and the uppercase letters `A - F` to represent values from 0 to 15.

A **hexatrigesimal** number is defined as a base-36 numeral system that uses the digits `0 – 9` and the uppercase letters `A - Z` to represent values from 0 to 35.

**Example 1:**

**Input:** n = 13

**Output:** "A91P1"

**Explanation:**

- `n2 = 13 * 13 = 169`. In hexadecimal, it converts to `(10 * 16) + 9 = 169`, which corresponds to `"A9"`.
- `n3 = 13 * 13 * 13 = 2197`. In hexatrigesimal, it converts to `(1 * 362) + (25 * 36) + 1 = 2197`, which corresponds to `"1P1"`.
- Concatenating both results gives `"A9" + "1P1" = "A91P1"`.

**Example 2:**

**Input:** n = 36

**Output:** "5101000"

**Explanation:**

- `n2 = 36 * 36 = 1296`. In hexadecimal, it converts to `(5 * 162) + (1 * 16) + 0 = 1296`, which corresponds to `"510"`.
- `n3 = 36 * 36 * 36 = 46656`. In hexatrigesimal, it converts to `(1 * 363) + (0 * 362) + (0 * 36) + 0 = 46656`, which corresponds to `"1000"`.
- Concatenating both results gives `"510" + "1000" = "5101000"`.

**Constraints:**

- `1 <= n <= 1000`

## Hints

- Implement a function `toBase(x, b)` that converts integer `x` into a string in base `b`, using digits `0–9` and letters `A-Z` as needed.
- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def concatHex36(self, n: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string concatHex36(int n) {
        
    }
};
```
