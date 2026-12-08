---
id: "3536"
slug: "maximum-product-of-two-digits"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","sorting"]
ac_rate: 81.67117523294259
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-product-of-two-digits/"
leetcode_com_url: "https://leetcode.com/problems/maximum-product-of-two-digits/"
---

# 3536. 两个数字的最大乘积 / Maximum Product of Two Digits

## 中文题目

给定一个正整数 `n`。

返回 **任意两位数字** 相乘所得的 **最大** 乘积。

**注意：**如果某个数字在 `n` 中出现多次，你可以多次使用该数字。

**示例 1：**

**输入：** n = 31

**输出：** 3

**解释：**

- `n` 的数字是 `[3, 1]`。
- 任意两位数字相乘的结果为：`3 * 1 = 3`。
- 最大乘积为 3。

**示例 2：**

**输入：** n = 22

**输出：** 4

**解释：**

- `n` 的数字是 `[2, 2]`。
- 任意两位数字相乘的结果为：`2 * 2 = 4`。
- 最大乘积为 4。

**示例 3：**

**输入：** n = 124

**输出：** 8

**解释：**

- `n` 的数字是 `[1, 2, 4]`。
- 任意两位数字相乘的结果为：`1 * 2 = 2`, `1 * 4 = 4`, `2 * 4 = 8`。
- 最大乘积为 8。

**提示：**

- `10 <= n <= 109`

## English Statement

You are given a positive integer `n`.

Return the **maximum** product of any two digits in `n`.

**Note:** You may use the **same** digit twice if it appears more than once in `n`.

**Example 1:**

**Input:** n = 31

**Output:** 3

**Explanation:**

- The digits of `n` are `[3, 1]`.
- The possible products of any two digits are: `3 * 1 = 3`.
- The maximum product is 3.

**Example 2:**

**Input:** n = 22

**Output:** 4

**Explanation:**

- The digits of `n` are `[2, 2]`.
- The possible products of any two digits are: `2 * 2 = 4`.
- The maximum product is 4.

**Example 3:**

**Input:** n = 124

**Output:** 8

**Explanation:**

- The digits of `n` are `[1, 2, 4]`.
- The possible products of any two digits are: `1 * 2 = 2`, `1 * 4 = 4`, `2 * 4 = 8`.
- The maximum product is 8.

**Constraints:**

- `10 <= n <= 109`

## Hints

- Use brute force

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxProduct(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxProduct(int n) {
        
    }
};
```
