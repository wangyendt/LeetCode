---
id: "343"
slug: "integer-break"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","dynamic-programming"]
ac_rate: 65.11169161253883
likes: 1567
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/integer-break/"
leetcode_com_url: "https://leetcode.com/problems/integer-break/"
---

# 343. 整数拆分 / Integer Break

## 中文题目

给定一个正整数 `n` ，将其拆分为 `k` 个 **正整数** 的和（ `k >= 2` ），并使这些整数的乘积最大化。

返回 *你可以获得的最大乘积* 。

**示例 1:**

```
输入: n = 2
输出: 1
解释: 2 = 1 + 1, 1 × 1 = 1。
```

**示例 2:**

```
输入: n = 10
输出: 36
解释: 10 = 3 + 3 + 4, 3 × 3 × 4 = 36。
```

**提示:**

- `2 <= n <= 58`

## English Statement

Given an integer `n`, break it into the sum of `k` **positive integers**, where `k >= 2`, and maximize the product of those integers.

Return *the maximum product you can get*.

**Example 1:**

```
Input: n = 2
Output: 1
Explanation: 2 = 1 + 1, 1 × 1 = 1.
```

**Example 2:**

```
Input: n = 10
Output: 36
Explanation: 10 = 3 + 3 + 4, 3 × 3 × 4 = 36.
```

**Constraints:**

- `2 <= n <= 58`

## Hints

- There is a simple O(n) solution to this problem.
- You may check the breaking results of *n* ranging from 7 to 10 to discover the regularities.

## Similar Questions

- [好因子的最大数目](https://leetcode.cn/problems/maximize-number-of-nice-divisors/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def integerBreak(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int integerBreak(int n) {
        
    }
};
```
