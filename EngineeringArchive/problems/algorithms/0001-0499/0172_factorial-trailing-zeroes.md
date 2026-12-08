---
id: "172"
slug: "factorial-trailing-zeroes"
difficulty: "Medium"
category: "Algorithms"
tags: ["math"]
ac_rate: 51.4103629814353
likes: 928
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/factorial-trailing-zeroes/"
leetcode_com_url: "https://leetcode.com/problems/factorial-trailing-zeroes/"
---

# 172. 阶乘后的零 / Factorial Trailing Zeroes

## 中文题目

给定一个整数 `n` ，返回 `n!` 结果中尾随零的数量。

提示 `n! = n * (n - 1) * (n - 2) * ... * 3 * 2 * 1`

**示例 1：**

```
输入：n = 3
输出：0
解释：3! = 6 ，不含尾随 0
```

**示例 2：**

```
输入：n = 5
输出：1
解释：5! = 120 ，有一个尾随 0
```

**示例 3：**

```
输入：n = 0
输出：0
```

**提示：**

- `0 <= n <= 104`

**进阶：**你可以设计并实现对数时间复杂度的算法来解决此问题吗？

## English Statement

Given an integer `n`, return *the number of trailing zeroes in* `n!`.

Note that `n! = n * (n - 1) * (n - 2) * ... * 3 * 2 * 1`.

**Example 1:**

```
Input: n = 3
Output: 0
Explanation: 3! = 6, no trailing zero.
```

**Example 2:**

```
Input: n = 5
Output: 1
Explanation: 5! = 120, one trailing zero.
```

**Example 3:**

```
Input: n = 0
Output: 0
```

**Constraints:**

- `0 <= n <= 104`

**Follow up:** Could you write a solution that works in logarithmic time complexity?

## Hints

_No hints available._

## Similar Questions

- [数字 1 的个数](https://leetcode.cn/problems/number-of-digit-one/) (Hard)
- [阶乘函数后 K 个零](https://leetcode.cn/problems/preimage-size-of-factorial-zeroes-function/) (Hard)
- [一个区间内所有数乘积的缩写](https://leetcode.cn/problems/abbreviating-the-product-of-a-range/) (Hard)
- [转角路径的乘积中最多能有几个尾随零](https://leetcode.cn/problems/maximum-trailing-zeros-in-a-cornered-path/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def trailingZeroes(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int trailingZeroes(int n) {
        
    }
};
```
