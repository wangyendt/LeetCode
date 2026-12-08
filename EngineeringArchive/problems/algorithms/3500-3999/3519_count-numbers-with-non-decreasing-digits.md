---
id: "3519"
slug: "count-numbers-with-non-decreasing-digits"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","string","dynamic-programming"]
ac_rate: 56.92974013474495
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-numbers-with-non-decreasing-digits/"
leetcode_com_url: "https://leetcode.com/problems/count-numbers-with-non-decreasing-digits/"
---

# 3519. 统计逐位非递减的整数 / Count Numbers with Non-Decreasing Digits 

## 中文题目

给你两个以字符串形式表示的整数 `l` 和 `r`，以及一个整数 `b`。返回在区间 `[l, r]` （闭区间）内，以 `b` 进制表示时，其每一位数字为 **非递减** 顺序的整数个数。

整数逐位 **非递减** 需要满足：当按从左到右（从最高有效位到最低有效位）读取时，每一位数字都大于或等于前一位数字。

由于答案可能非常大，请返回对 `109 + 7` **取余** 后的结果。

**示例 1：**

**输入：** l = "23", r = "28", b = 8

**输出：** 3

**解释：**

- 从 23 到 28 的数字在 8 进制下为：27、30、31、32、33 和 34。
- 其中，27、33 和 34 的数字是非递减的。因此，输出为 3。

**示例 2：**

**输入：** l = "2", r = "7", b = 2

**输出：** 2

**解释：**

- 从 2 到 7 的数字在 2 进制下为：10、11、100、101、110 和 111。
- 其中，11 和 111 的数字是非递减的。因此，输出为 2。

**提示：**

- `1 <= l.length <= r.length <= 100`
- `2 <= b <= 10`
- `l` 和 `r` 仅由数字（`0-9`）组成。
- `l` 表示的值小于或等于 `r` 表示的值。
- `l` 和 `r` 不包含前导零。

## English Statement

You are given two integers, `l` and `r`, represented as strings, and an integer `b`. Return the count of integers in the inclusive range `[l, r]` whose digits are in **non-decreasing** order when represented in base `b`.

An integer is considered to have **non-decreasing** digits if, when read from left to right (from the most significant digit to the least significant digit), each digit is greater than or equal to the previous one.

Since the answer may be too large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** l = "23", r = "28", b = 8

**Output:** 3

**Explanation:**

- The numbers from 23 to 28 in base 8 are: 27, 30, 31, 32, 33, and 34.
- Out of these, 27, 33, and 34 have non-decreasing digits. Hence, the output is 3.

**Example 2:**

**Input:** l = "2", r = "7", b = 2

**Output:** 2

**Explanation:**

- The numbers from 2 to 7 in base 2 are: 10, 11, 100, 101, 110, and 111.
- Out of these, 11 and 111 have non-decreasing digits. Hence, the output is 2.

**Constraints:**

- `1 <= l.length <= r.length <= 100`
- `2 <= b <= 10`
- `l` and `r` consist only of digits.
- The value represented by `l` is less than or equal to the value represented by `r`.
- `l` and `r` do not contain leading zeros.

## Hints

- Use digit dynamic programming.

## Similar Questions

- [统计整数数目](https://leetcode.cn/problems/count-of-integers/) (Hard)
- [范围中美丽整数的数目](https://leetcode.cn/problems/number-of-beautiful-integers-in-the-range/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countNumbers(self, l: str, r: str, b: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countNumbers(string l, string r, int b) {
        
    }
};
```
