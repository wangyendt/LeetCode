---
id: "3765"
slug: "complete-prime-number"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","enumeration","number-theory"]
ac_rate: 45.11245038953403
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/complete-prime-number/"
leetcode_com_url: "https://leetcode.com/problems/complete-prime-number/"
---

# 3765. 完全质数 / Complete Prime Number

## 中文题目

给你一个整数 `num`。

如果一个数 `num` 的每一个 **前缀** 和每一个 **后缀** 都是 **质数**，则称该数为 **完全质数**。

如果 `num` 是完全质数，返回 `true`，否则返回 `false`。

**注意**：

- 一个数的 **前缀** 是由该数的 **前** `k` 位数字构成的。
- 一个数的 **后缀** 是由该数的 **后** `k` 位数字构成的。
- **质数** 是大于 1 且只有两个因子（1 和它本身）的自然数。
- 个位数只有在它是 **质数** 时才被视为完全质数。

**示例 1：**

**输入：**num = 23

**输出：**true

**解释：**

- `num = 23` 的前缀是 2 和 23，它们都是质数。
- `num = 23` 的后缀是 3 和 23，它们都是质数。
- 所有的前缀和后缀都是质数，所以 23 是完全质数，答案是 `true`。

**示例 2：**

**输入：**num = 39

**输出：**false

**解释：**

- `num = 39` 的前缀是 3 和 39。3 是质数，但 39 不是质数。
- `num = 39` 的后缀是 9 和 39。9 和 39 都不是质数。
- 至少有一个前缀或后缀不是质数，所以 39 不是完全质数，答案是 `false`。

**示例 3：**

**输入：**num = 7

**输出：**true

**解释：**

- 7 是质数，所以它的所有前缀和后缀都是质数，答案是 `true`。

**提示：**

- `1 <= num <= 109`

## English Statement

You are given an integer `num`.

A number `num` is called a **Complete Prime Number** if every **prefix** and every **suffix** of `num` is **prime**.

Return `true` if `num` is a Complete Prime Number, otherwise return `false`.

**Note**:

- A **prefix** of a number is formed by the **first** `k` digits of the number.
- A **suffix** of a number is formed by the **last** `k` digits of the number.
- Single-digit numbers are considered Complete Prime Numbers only if they are **prime**.

**Example 1:**

**Input:** num = 23

**Output:** true

**Explanation:**

- **​​​​​​​**Prefixes of `num = 23` are 2 and 23, both are prime.
- Suffixes of `num = 23` are 3 and 23, both are prime.
- All prefixes and suffixes are prime, so 23 is a Complete Prime Number and the answer is `true`.

**Example 2:**

**Input:** num = 39

**Output:** false

**Explanation:**

- Prefixes of `num = 39` are 3 and 39. 3 is prime, but 39 is not prime.
- Suffixes of `num = 39` are 9 and 39. Both 9 and 39 are not prime.
- At least one prefix or suffix is not prime, so 39 is not a Complete Prime Number and the answer is `false`.

**Example 3:**

**Input:** num = 7

**Output:** true

**Explanation:**

- 7 is prime, so all its prefixes and suffixes are prime and the answer is `true`.

**Constraints:**

- `1 <= num <= 109`

## Hints

- Check primality for all prefixes and all suffixes of `num` and return true only if every one is prime.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def completePrime(self, num: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool completePrime(int num) {
        
    }
};
```
