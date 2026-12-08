---
id: "3754"
slug: "concatenate-non-zero-digits-and-multiply-by-sum-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 68.19638299027861
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/concatenate-non-zero-digits-and-multiply-by-sum-i/"
leetcode_com_url: "https://leetcode.com/problems/concatenate-non-zero-digits-and-multiply-by-sum-i/"
---

# 3754. 连接非零数字并乘以其数字和 I / Concatenate Non-Zero Digits and Multiply by Sum I

## 中文题目

给你一个整数 `n`。

将 `n` 中所有的 **非零数字** 按照它们的原始顺序连接起来，形成一个新的整数 `x`。如果不存在 **非零数字** ，则 `x = 0`。

`sum` 为 `x` 中所有数字的 **数字和** 。

返回一个整数，表示 `x * sum` 的值。

**示例 1：**

**输入：** n = 10203004

**输出：** 12340

**解释：**

- 非零数字是 1、2、3 和 4。因此，`x = 1234`。
- 数字和为 `sum = 1 + 2 + 3 + 4 = 10`。
- 因此，答案是 `x * sum = 1234 * 10 = 12340`。

**示例 2：**

**输入：** n = 1000

**输出：** 1

**解释：**

- 非零数字是 1，因此 `x = 1` 且 `sum = 1`。
- 因此，答案是 `x * sum = 1 * 1 = 1`。

**提示：**

- `0 <= n <= 109`

## English Statement

You are given an integer `n`.

Form a new integer `x` by concatenating all the **non-zero digits** of `n` in their original order. If there are no **non-zero** digits, `x = 0`.

Let `sum` be the **sum of digits** in `x`.

Return an integer representing the value of `x * sum`.

**Example 1:**

**Input:** n = 10203004

**Output:** 12340

**Explanation:**

- The non-zero digits are 1, 2, 3, and 4. Thus, `x = 1234`.
- The sum of digits is `sum = 1 + 2 + 3 + 4 = 10`.
- Therefore, the answer is `x * sum = 1234 * 10 = 12340`.

**Example 2:**

**Input:** n = 1000

**Output:** 1

**Explanation:**

- The non-zero digit is 1, so `x = 1` and `sum = 1`.
- Therefore, the answer is `x * sum = 1 * 1 = 1`.

**Constraints:**

- `0 <= n <= 109`

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumAndMultiply(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long sumAndMultiply(int n) {
        
    }
};
```
