---
id: "3622"
slug: "check-divisibility-by-digit-sum-and-product"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 71.18581682105392
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/check-divisibility-by-digit-sum-and-product/"
leetcode_com_url: "https://leetcode.com/problems/check-divisibility-by-digit-sum-and-product/"
---

# 3622. 判断整除性 / Check Divisibility by Digit Sum and Product

## 中文题目

给你一个正整数 `n`。请判断 `n` 是否可以被以下两值之和 **整除**：

- `n` 的 **数字和**（即其各个位数之和）。
- `n` 的 **数字积**（即其各个位数之积）。

如果 `n` 能被该和整除，返回 `true`；否则，返回 `false`。

**示例 1：**

**输入：** n = 99

**输出：** true

**解释：**

因为 99 可以被其数字和 (9 + 9 = 18) 与数字积 (9 \* 9 = 81) 之和 (18 + 81 = 99) 整除，因此输出为 true。

**示例 2：**

**输入：** n = 23

**输出：** false

**解释：**

因为 23 无法被其数字和 (2 + 3 = 5) 与数字积 (2 \* 3 = 6) 之和 (5 + 6 = 11) 整除，因此输出为 false。

**提示：**

- `1 <= n <= 106`

## English Statement

You are given a positive integer `n`. Determine whether `n` is divisible by the **sum** of the following two values:

- The **digit sum** of `n` (the sum of its digits).
- The **digit** **product** of `n` (the product of its digits).

Return `true` if `n` is divisible by this sum; otherwise, return `false`.

**Example 1:**

**Input:** n = 99

**Output:** true

**Explanation:**

Since 99 is divisible by the sum (9 + 9 = 18) plus product (9 \* 9 = 81) of its digits (total 99), the output is true.

**Example 2:**

**Input:** n = 23

**Output:** false

**Explanation:**

Since 23 is not divisible by the sum (2 + 3 = 5) plus product (2 \* 3 = 6) of its digits (total 11), the output is false.

**Constraints:**

- `1 <= n <= 106`

## Hints

- Compute the digits' sum and product, then check if `n % (sum + product) == 0`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def checkDivisibility(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkDivisibility(int n) {
        
    }
};
```
