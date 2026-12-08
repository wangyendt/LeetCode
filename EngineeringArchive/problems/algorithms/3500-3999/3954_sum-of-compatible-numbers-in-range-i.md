---
id: "3954"
slug: "sum-of-compatible-numbers-in-range-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","dynamic-programming","enumeration"]
ac_rate: 63.07692307692308
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-compatible-numbers-in-range-i/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-compatible-numbers-in-range-i/"
---

# 3954. 区间内的兼容数字之和 I / Sum of Compatible Numbers in Range I

## 中文题目

给你两个整数 `n` 和 `k`。

如果一个 **正** 整数 `x` 同时满足以下两个条件，则称其为 **兼容** 整数：

- `abs(n - x) <= k`
- `(n & x) == 0`

返回所有 **兼容** 整数 `x` 的总和。

**注意：**

- 这里，`&` 表示 **按位与** 运算符。
- 整数 `i` 和 `j` 之间的 **绝对** 差定义为 `abs(i - j)`。

**示例 1：**

**输入：** n = 2, k = 3

**输出：** 10

**解释：**

兼容整数为：

- `x = 1`，因为 `abs(2 - 1) = 1` 且 `2 & 1 = 0`。
- `x = 4`，因为 `abs(2 - 4) = 2` 且 `2 & 4 = 0`。
- `x = 5`，因为 `abs(2 - 5) = 3` 且 `2 & 5 = 0`。

因此，答案为 `1 + 4 + 5 = 10`。

**示例 2：**

**输入：** n = 5, k = 1

**输出：** 0

**解释：**

区间 `[4, 6]` 中没有兼容整数。因此，答案为 0。

**提示：**

- `1 <= n <= 100`
- `1 <= k <= 100`

## English Statement

You are given two integers `n` and `k`.

A **positive** integer `x` is called **compatible** if it satisfies both of the following conditions:

- `abs(n - x) <= k`
- `(n & x) == 0`

Return the sum of all **compatible** integers `x`.

**Note**:

- Here, `&` denotes the **bitwise AND** operator.
- The **absolute** difference between integers `i` and `j` is defined as `abs(i - j)`.

**Example 1:**

**Input:** n = 2, k = 3

**Output:** 10

**Explanation:**

The compatible integers are:

- `x = 1`, since `abs(2 - 1) = 1` and `2 & 1 = 0`.
- `x = 4`, since `abs(2 - 4) = 2` and `2 & 4 = 0`.
- `x = 5`, since `abs(2 - 5) = 3` and `2 & 5 = 0`.

Thus, the answer is `1 + 4 + 5 = 10`.

**Example 2:**

**Input:** n = 5, k = 1

**Output:** 0

**Explanation:**

There are no compatible integers in the range `[4, 6]`. Thus, the answer is 0.

**Constraints:**

- `1 <= n <= 100`
- `1 <= k <= 100`

## Hints

- The condition `abs(n - x) <= k` means `x` is in the range `[n - k, n + k]`.
- Since `x` must be positive, start checking from `max(1, n - k)`.
- Iterate through all values in this range and add `x` to the answer when `(n & x) == 0`.

## Similar Questions

- [区间内的兼容数字之和 II](https://leetcode.cn/problems/sum-of-compatible-numbers-in-range-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def sumOfGoodIntegers(self, n: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumOfGoodIntegers(int n, int k) {
        
    }
};
```
