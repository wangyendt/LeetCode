---
id: "50"
slug: "powx-n"
difficulty: "Medium"
category: "Algorithms"
tags: ["recursion","math"]
ac_rate: 39.18337160821683
likes: 1566
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/powx-n/"
leetcode_com_url: "https://leetcode.com/problems/powx-n/"
---

# 50. Pow(x, n)

## 中文题目

实现 [pow(*x*, *n*)](https://www.cplusplus.com/reference/valarray/pow/) ，即计算 `x` 的整数 `n` 次幂函数（即，`xn`<sup> </sup>）。

**示例 1：**

```
输入：x = 2.00000, n = 10
输出：1024.00000
```

**示例 2：**

```
输入：x = 2.10000, n = 3
输出：9.26100
```

**示例 3：**

```
输入：x = 2.00000, n = -2
输出：0.25000
解释：2-2 = 1/22 = 1/4 = 0.25
```

**提示：**

- `-100.0 < x < 100.0`
- `-231 <= n <= 231-1`
- `n` 是一个整数
- 要么 `x` 不为零，要么 `n > 0` 。
- `-104 <= xn <= 104`

## English Statement

Implement [pow(x, n)](http://www.cplusplus.com/reference/valarray/pow/), which calculates `x` raised to the power `n` (i.e., `xn`).

**Example 1:**

```
Input: x = 2.00000, n = 10
Output: 1024.00000
```

**Example 2:**

```
Input: x = 2.10000, n = 3
Output: 9.26100
```

**Example 3:**

```
Input: x = 2.00000, n = -2
Output: 0.25000
Explanation: 2-2 = 1/22 = 1/4 = 0.25
```

**Constraints:**

- `-100.0 < x < 100.0`
- `-231 <= n <= 231-1`
- `n` is an integer.
- Either `x` is not zero or `n > 0`.
- `-104 <= xn <= 104`

## Hints

_No hints available._

## Similar Questions

- [x 的平方根 ](https://leetcode.cn/problems/sqrtx/) (Easy)
- [超级次方](https://leetcode.cn/problems/super-pow/) (Medium)
- [猴子碰撞的方法数](https://leetcode.cn/problems/count-collisions-of-monkeys-on-a-polygon/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def myPow(self, x: float, n: int) -> float:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    double myPow(double x, int n) {
        
    }
};
```
