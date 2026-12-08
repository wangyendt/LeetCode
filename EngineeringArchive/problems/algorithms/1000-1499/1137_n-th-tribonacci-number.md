---
id: "1137"
slug: "n-th-tribonacci-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["memoization","math","dynamic-programming"]
ac_rate: 60.687115045343404
likes: 367
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/n-th-tribonacci-number/"
leetcode_com_url: "https://leetcode.com/problems/n-th-tribonacci-number/"
---

# 1137. 第 N 个泰波那契数 / N-th Tribonacci Number

## 中文题目

泰波那契序列 T<sub>n</sub> 定义如下：

T<sub>0</sub> = 0, T<sub>1</sub> = 1, T<sub>2</sub> = 1, 且在 n >= 0 的条件下 T<sub>n+3</sub> = T<sub>n</sub> + T<sub>n+1</sub> + T<sub>n+2</sub>

给你整数 `n`，请返回第 n 个泰波那契数 T<sub>n </sub>的值。

**示例 1：**

```
输入：n = 4
输出：4
解释：
T_3 = 0 + 1 + 1 = 2
T_4 = 1 + 1 + 2 = 4
```

**示例 2：**

```
输入：n = 25
输出：1389537
```

**提示：**

- `0 <= n <= 37`
- 答案保证是一个 32 位整数，即 `answer <= 2^31 - 1`。

## English Statement

The Tribonacci sequence T<sub>n</sub> is defined as follows:

T<sub>0</sub> = 0, T<sub>1</sub> = 1, T<sub>2</sub> = 1, and T<sub>n+3</sub> = T<sub>n</sub> + T<sub>n+1</sub> + T<sub>n+2</sub> for n >= 0.

Given `n`, return the value of T<sub>n</sub>.

**Example 1:**

```
Input: n = 4
Output: 4
Explanation:
T_3 = 0 + 1 + 1 = 2
T_4 = 1 + 1 + 2 = 4
```

**Example 2:**

```
Input: n = 25
Output: 1389537
```

**Constraints:**

- `0 <= n <= 37`
- The answer is guaranteed to fit within a 32-bit integer, ie. `answer <= 2^31 - 1`.

## Hints

- Make an array F of length 38, and set F\[0\] = 0, F\[1\] = F\[2\] = 1.
- Now write a loop where you set F\[n+3\] = F\[n\] + F\[n+1\] + F\[n+2\], and return F\[n\].

## Similar Questions

- [爬楼梯](https://leetcode.cn/problems/climbing-stairs/) (Easy)
- [斐波那契数](https://leetcode.cn/problems/fibonacci-number/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def tribonacci(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int tribonacci(int n) {
        
    }
};
```
