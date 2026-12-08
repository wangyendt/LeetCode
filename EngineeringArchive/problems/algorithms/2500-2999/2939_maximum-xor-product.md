---
id: "2939"
slug: "maximum-xor-product"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","bit-manipulation","math"]
ac_rate: 33.92671607674725
likes: 21
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-xor-product/"
leetcode_com_url: "https://leetcode.com/problems/maximum-xor-product/"
---

# 2939. 最大异或乘积 / Maximum Xor Product

## 中文题目

给你三个整数 `a` ，`b` 和 `n` ，请你返回 `(a XOR x) * (b XOR x)` 的 **最大值** 且 `x` 需要满足 `0 <= x < 2n`。

由于答案可能会很大，返回它对 `109 + 7` **取余** 后的结果。

**注意**，`XOR` 是按位异或操作。

**示例 1：**

```
输入：a = 12, b = 5, n = 4
输出：98
解释：当 x = 2 时，(a XOR x) = 14 且 (b XOR x) = 7 。所以，(a XOR x) * (b XOR x) = 98 。
98 是所有满足 0 <= x < 2n 中 (a XOR x) * (b XOR x) 的最大值。
```

**示例 2：**

```
输入：a = 6, b = 7 , n = 5
输出：930
解释：当 x = 25 时，(a XOR x) = 31 且 (b XOR x) = 30 。所以，(a XOR x) * (b XOR x) = 930 。
930 是所有满足 0 <= x < 2n 中 (a XOR x) * (b XOR x) 的最大值。
```

**示例 3：**

```
输入：a = 1, b = 6, n = 3
输出：12
解释： 当 x = 5 时，(a XOR x) = 4 且 (b XOR x) = 3 。所以，(a XOR x) * (b XOR x) = 12 。
12 是所有满足 0 <= x < 2n 中 (a XOR x) * (b XOR x) 的最大值。
```

**提示：**

- `0 <= a, b < 250`
- `0 <= n <= 50`

## English Statement

Given three integers `a`, `b`, and `n`, return *the **maximum value** of* `(a XOR x) * (b XOR x)` *where* `0 <= x < 2n`.

Since the answer may be too large, return it **modulo** `109 + 7`.

**Note** that `XOR` is the bitwise XOR operation.

**Example 1:**

```
Input: a = 12, b = 5, n = 4
Output: 98
Explanation: For x = 2, (a XOR x) = 14 and (b XOR x) = 7. Hence, (a XOR x) * (b XOR x) = 98. 
It can be shown that 98 is the maximum value of (a XOR x) * (b XOR x) for all 0 <= x < 2n.
```

**Example 2:**

```
Input: a = 6, b = 7 , n = 5
Output: 930
Explanation: For x = 25, (a XOR x) = 31 and (b XOR x) = 30. Hence, (a XOR x) * (b XOR x) = 930.
It can be shown that 930 is the maximum value of (a XOR x) * (b XOR x) for all 0 <= x < 2n.
```

**Example 3:**

```
Input: a = 1, b = 6, n = 3
Output: 12
Explanation: For x = 5, (a XOR x) = 4 and (b XOR x) = 3. Hence, (a XOR x) * (b XOR x) = 12.
It can be shown that 12 is the maximum value of (a XOR x) * (b XOR x) for all 0 <= x < 2n.
```

**Constraints:**

- `0 <= a, b < 250`
- `0 <= n <= 50`

## Hints

- Iterate over bits from most significant to least significant.
- For the `ith` bit, if both `a` and `b` have the same value, we can always make `x`’s `ith` bit different from `a` and `b`, so `a ^ x` and `b ^ x` both have the `ith bit set.`
- Otherwise, we can only set the `ith` bit of one of `a ^ x` or `b ^ x`. Depending on the previous bits of `a ^ x` or `b ^ x`, we should set the smaller value’s `ith` bit.

## Similar Questions

- [操作后的最大异或和](https://leetcode.cn/problems/maximum-xor-after-operations/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumXorProduct(self, a: int, b: int, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumXorProduct(long long a, long long b, int n) {
        
    }
};
```
