---
id: "3370"
slug: "smallest-number-with-all-set-bits"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","math"]
ac_rate: 83.22715128739614
likes: 24
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/smallest-number-with-all-set-bits/"
leetcode_com_url: "https://leetcode.com/problems/smallest-number-with-all-set-bits/"
---

# 3370. 仅含置位位的最小整数 / Smallest Number With All Set Bits

## 中文题目

给你一个正整数 `n`。

返回 **大于等于** `n` 且二进制表示仅包含 **置位** 位的 **最小** 整数 `x` 。

**置位** 位指的是二进制表示中值为 `1` 的位。

**示例 1：**

**输入：** n = 5

**输出：** 7

**解释：**

7 的二进制表示是 `"111"`。

**示例 2：**

**输入：** n = 10

**输出：** 15

**解释：**

15 的二进制表示是 `"1111"`。

**示例 3：**

**输入：** n = 3

**输出：** 3

**解释：**

3 的二进制表示是 `"11"`。

**提示：**

- `1 <= n <= 1000`

## English Statement

You are given a *positive* number `n`.

Return the **smallest** number `x` **greater than** or **equal to** `n`, such that the binary representation of `x` contains only set bits

**Example 1:**

**Input:** n = 5

**Output:** 7

**Explanation:**

The binary representation of 7 is `"111"`.

**Example 2:**

**Input:** n = 10

**Output:** 15

**Explanation:**

The binary representation of 15 is `"1111"`.

**Example 3:**

**Input:** n = 3

**Output:** 3

**Explanation:**

The binary representation of 3 is `"11"`.

**Constraints:**

- `1 <= n <= 1000`

## Hints

- Find the strictly greater power of 2, and subtract 1 from it.

## Similar Questions

- [K 连续位的最小翻转次数](https://leetcode.cn/problems/minimum-number-of-k-consecutive-bit-flips/) (Hard)
- [转换数字的最少位翻转次数](https://leetcode.cn/problems/minimum-bit-flips-to-convert-number/) (Easy)
- [魔法序列的数组乘积之和](https://leetcode.cn/problems/find-sum-of-array-product-of-magical-sequences/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def smallestNumber(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int smallestNumber(int n) {
        
    }
};
```
