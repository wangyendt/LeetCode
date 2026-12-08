---
id: "509"
slug: "fibonacci-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["recursion","memoization","math","dynamic-programming"]
ac_rate: 65.27615075858128
likes: 919
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/fibonacci-number/"
leetcode_com_url: "https://leetcode.com/problems/fibonacci-number/"
---

# 509. 斐波那契数 / Fibonacci Number

## 中文题目

**斐波那契数** （通常用 `F(n)` 表示）形成的序列称为 **斐波那契数列** 。该数列由 `0` 和 `1` 开始，后面的每一项数字都是前面两项数字的和。也就是：

```
F(0) = 0，F(1) = 1
F(n) = F(n - 1) + F(n - 2)，其中 n > 1
```

给定 `n` ，请计算 `F(n)` 。

**示例 1：**

```
输入：n = 2
输出：1
解释：F(2) = F(1) + F(0) = 1 + 0 = 1
```

**示例 2：**

```
输入：n = 3
输出：2
解释：F(3) = F(2) + F(1) = 1 + 1 = 2
```

**示例 3：**

```
输入：n = 4
输出：3
解释：F(4) = F(3) + F(2) = 2 + 1 = 3
```

**提示：**

- `0 <= n <= 30`

## English Statement

The **Fibonacci numbers**, commonly denoted `F(n)` form a sequence, called the **Fibonacci sequence**, such that each number is the sum of the two preceding ones, starting from `0` and `1`. That is,

```
F(0) = 0, F(1) = 1
F(n) = F(n - 1) + F(n - 2), for n > 1.
```

Given `n`, calculate `F(n)`.

**Example 1:**

```
Input: n = 2
Output: 1
Explanation: F(2) = F(1) + F(0) = 1 + 0 = 1.
```

**Example 2:**

```
Input: n = 3
Output: 2
Explanation: F(3) = F(2) + F(1) = 1 + 1 = 2.
```

**Example 3:**

```
Input: n = 4
Output: 3
Explanation: F(4) = F(3) + F(2) = 2 + 1 = 3.
```

**Constraints:**

- `0 <= n <= 30`

## Hints

_No hints available._

## Similar Questions

- [爬楼梯](https://leetcode.cn/problems/climbing-stairs/) (Easy)
- [将数组拆分成斐波那契序列](https://leetcode.cn/problems/split-array-into-fibonacci-sequence/) (Medium)
- [最长的斐波那契子序列的长度](https://leetcode.cn/problems/length-of-longest-fibonacci-subsequence/) (Medium)
- [第 N 个泰波那契数](https://leetcode.cn/problems/n-th-tribonacci-number/) (Easy)
- [连续三项斐波那契数之和](https://leetcode.cn/problems/three-fibonacci-sum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def fib(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int fib(int n) {
        
    }
};
```
