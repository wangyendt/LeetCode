---
id: "4022"
slug: "k-th-digit-in-infinite-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","binary-search"]
ac_rate: 46.15842763549732
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/k-th-digit-in-infinite-string/"
leetcode_com_url: "https://leetcode.com/problems/k-th-digit-in-infinite-string/"
---

# 4022. 无限字符串里第 K 个数字 / K-th Digit in Infinite String

## 中文题目

给你一个整数 `k` 。

一个 **无限** 字符串是通过将所有 **正** 整数的 **十进制** 表示不添加任何分隔符 **拼接** 而成的字符串。

对于每个非负整数 `b` ，块 `b` 包含从 `10 * b` 到 `10 * b + 9` 的 **正** 整数。每个块中的整数按以下方式附加：

- 如果 `b` 是偶数，则按 **递增** 顺序附加整数。
- 如果 `b` 是奇数，则按 **递减** 顺序附加整数。

因此，字符串以整数 1 到 9 开始，接着是 19 到 10 ，然后是 20 到 29 ，接着是 39 到 30 ，依此类推。

返回该字符串的第 `k` 位数字（下标从 1 开始）。

**示例 1：**

**输入：** k = 4

**输出：** 4

**解释：**

字符串的开头为 `"123456789.."` 。第 4 位数字是 `'4'` 。

**示例 2：**

**输入：** k = 15

**输出：** 7

**解释：**

字符串的开头为 `"123456789191817.."` 。第 15 位数字是 `'7'` 。

**示例 3：**

**输入：** k = 11

**输出：** 9

**解释：**

字符串的开头为 `"12345678919.."` 。第 11 位数字是 `'9'` 。

**提示：**

- `1 <= k <= 1015`

## English Statement

You are given an integer `k`.

An **infinite** string is formed by **concatenating** the **decimal** representations of the **positive** integers, without separators.

For every nonnegative integer `b`, block `b` contains the **positive** integers from `10 * b` through `10 * b + 9`. The integers in each block are appended as follows:

- If `b` is even, append the integers in **increasing** order.
- If `b` is odd, append the integers in **decreasing** order.

Therefore, the string starts with the integers 1 through 9, followed by 19 through 10, then 20 through 29, then 39 through 30, and so on.

Return the `kth` digit (1-indexed) of this string.

**Example 1:**

**Input:** k = 4

**Output:** 4

**Explanation:**

The string begins as `"123456789.."`. The 4<sup>th</sup> digit is `'4'`.

**Example 2:**

**Input:** k = 15

**Output:** 7

**Explanation:**

The string begins as `"123456789191817.."`. The 15<sup>th</sup> digit is `'7'`.

**Example 3:**

**Input:** k = 11

**Output:** 9

**Explanation:**

The string begins as `"12345678919.."`. The 11<sup>th</sup> digit is `'9'`.

**Constraints:**

- `1 <= k <= 1015`

## Hints

- The order inside a block does not affect its total number of digits. After finishing block `b`, the string has used exactly the same number of digits as writing all integers from 1 through `10 * b + 9` in the usual order.
- Write a function that computes the total number of decimal digits needed to write all integers from 1 through `x`. Compute it by grouping numbers according to their digit length.
- Binary search for the first block `b` whose cumulative number of digits is at least `k`. Then subtract the number of digits before that block to obtain the 1-indexed position inside the block.
- For `b > 0`, all 10 integers in the block have the same number of digits. Use the position inside the block to determine which integer and which digit it refers to. If `b` is odd, remember that the integers appear in decreasing order.

## Similar Questions

- [第 N 位数字](https://leetcode.cn/problems/nth-digit/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def kthDigit(self, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int kthDigit(long long k) {
        
    }
};
```
