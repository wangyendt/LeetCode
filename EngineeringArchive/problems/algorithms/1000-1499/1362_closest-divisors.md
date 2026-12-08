---
id: "1362"
slug: "closest-divisors"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","prime-factorization"]
ac_rate: 58.28843762950684
likes: 37
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/closest-divisors/"
leetcode_com_url: "https://leetcode.com/problems/closest-divisors/"
---

# 1362. 最接近的因数 / Closest Divisors

## 中文题目

给你一个整数 `num`，请你找出同时满足下面全部要求的两个整数：

- 两数乘积等于 `num + 1` 或 `num + 2`
- 以绝对差进行度量，两数大小最接近

你可以按任意顺序返回这两个整数。

**示例 1：**

```
输入：num = 8
输出：[3,3]
解释：对于 num + 1 = 9，最接近的两个因数是 3 & 3；对于 num + 2 = 10, 最接近的两个因数是 2 & 5，因此返回 3 & 3 。
```

**示例 2：**

```
输入：num = 123
输出：[5,25]
```

**示例 3：**

```
输入：num = 999
输出：[40,25]
```

**提示：**

- `1 <= num <= 10^9`

## English Statement

Given an integer `num`, find the closest two integers in absolute difference whose product equals `num + 1` or `num + 2`.

Return the two integers in any order.

**Example 1:**

```
Input: num = 8
Output: [3,3]
Explanation: For num + 1 = 9, the closest divisors are 3 & 3, for num + 2 = 10, the closest divisors are 2 & 5, hence 3 & 3 is chosen.
```

**Example 2:**

```
Input: num = 123
Output: [5,25]
```

**Example 3:**

```
Input: num = 999
Output: [40,25]
```

**Constraints:**

- `1 <= num <= 10^9`

## Hints

- Find the divisors of n+1 and n+2.
- To find the divisors of a number, you only need to iterate to the square root of that number.

## Similar Questions

- [数组乘积中的不同质因数数目](https://leetcode.cn/problems/distinct-prime-factors-of-product-of-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def closestDivisors(self, num: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> closestDivisors(int num) {
        
    }
};
```
