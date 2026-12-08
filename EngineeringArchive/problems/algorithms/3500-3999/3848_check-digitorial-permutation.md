---
id: "3848"
slug: "check-digitorial-permutation"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","counting"]
ac_rate: 53.971354166666664
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-digitorial-permutation/"
leetcode_com_url: "https://leetcode.com/problems/check-digitorial-permutation/"
---

# 3848. 阶数数字排列 / Check Digitorial Permutation

## 中文题目

给你一个整数 `n`。

如果一个数字的所有位数的 **阶乘** 之和 **等于** 数字本身，则称其为 **阶数数字**（**digitorial**）。

判断是否存在 `n` 的 **任意排列**（包括原始顺序），可以形成一个 **阶数数字**。

如果存在这样的 **排列**，返回 `true`；否则，返回 `false`。

**注意：**

- 非负整数 `x` 的 **阶乘**（记作 `x!`）是所有小于或等于 `x` 的正整数的 **乘积**，且 `0! = 1`。
- **排列** 是一个数字所有位数的重新排列，**且不能以零开头**。任何以零开头的排列都是无效的。

**示例 1：**

**输入：** n = 145

**输出：** true

**解释：**

数字 145 本身是一个阶数数字，因为 `1! + 4! + 5! = 1 + 24 + 120 = 145`。因此，答案为 `true`。

**示例 2：**

**输入：** n = 10

**输出：** false

**解释：**​​​​​​​

数字 10 不是阶数数字，因为 `1! + 0! = 2` 不等于 10。同时，排列 `"01"` 是无效的，因为它以零开头。

**提示：**

- `1 <= n <= 109`

## English Statement

You are given an integer `n`.

A number is called **digitorial** if the sum of the **factorials** of its digits is **equal** to the number itself.

Determine whether **any permutation** of `n` (including the original order) forms a **digitorial** number.

Return `true` if such a **permutation** exists, otherwise return `false`.

**Note**:

- The **factorial** of a non-negative integer `x`, denoted as `x!`, is the **product** of all positive integers **less than or equal** to `x`, and `0! = 1`.
- A **permutation** is a rearrangement of all the digits of a number that does **not** start with zero. Any arrangement starting with zero is invalid.

**Example 1:**

**Input:** n = 145

**Output:** true

**Explanation:**

The number 145 itself is digitorial since `1! + 4! + 5! = 1 + 24 + 120 = 145`. Thus, the answer is `true`.

**Example 2:**

**Input:** n = 10

**Output:** false

**Explanation:**​​​​​​​

10 is not digitorial since `1! + 0! = 2` is not equal to 10, and the permutation `"01"` is invalid because it starts with zero.

**Constraints:**

- `1 <= n <= 109`

## Hints

- Precompute the factorial of digits `0` to `9` and compute the sum of factorials of the digits.
- Check whether the digits of this sum can be formed using exactly the digits of `n` (no leading zero allowed).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isDigitorialPermutation(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isDigitorialPermutation(int n) {
        
    }
};
```
