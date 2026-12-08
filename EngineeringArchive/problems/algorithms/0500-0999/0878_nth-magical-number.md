---
id: "878"
slug: "nth-magical-number"
difficulty: "Hard"
category: "Algorithms"
tags: ["math","binary-search","inclusion-exclusion-principle","least-common-multiple"]
ac_rate: 40.71501698543441
likes: 265
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/nth-magical-number/"
leetcode_com_url: "https://leetcode.com/problems/nth-magical-number/"
---

# 878. 第 N 个神奇数字 / Nth Magical Number

## 中文题目

一个正整数如果能被 `a` 或 `b` 整除，那么它是神奇的。

给定三个整数 `n` , `a` , `b` ，返回第 `n` 个神奇的数字。因为答案可能很大，所以返回答案 **对** `109 + 7` **取模** 后的值。

**示例 1：**

```
输入：n = 1, a = 2, b = 3
输出：2
```

**示例 2：**

```
输入：n = 4, a = 2, b = 3
输出：6
```

**提示：**

- `1 <= n <= 109`
- `2 <= a, b <= 4 * 104`

## English Statement

A positive integer is *magical* if it is divisible by either `a` or `b`.

Given the three integers `n`, `a`, and `b`, return the `nth` magical number. Since the answer may be very large, **return it modulo** `109 + 7`.

**Example 1:**

```
Input: n = 1, a = 2, b = 3
Output: 2
```

**Example 2:**

```
Input: n = 4, a = 2, b = 3
Output: 6
```

**Constraints:**

- `1 <= n <= 109`
- `2 <= a, b <= 4 * 104`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def nthMagicalNumber(self, n: int, a: int, b: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int nthMagicalNumber(int n, int a, int b) {
        
    }
};
```
