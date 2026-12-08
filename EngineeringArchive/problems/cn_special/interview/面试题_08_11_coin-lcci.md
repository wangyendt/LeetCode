---
id: "面试题 08.11"
slug: "coin-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["array","math","dynamic-programming"]
ac_rate: 49.830371007784144
likes: 299
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/coin-lcci/"
leetcode_com_url: "https://leetcode.com/problems/coin-lcci/"
---

# 面试题 08.11. 硬币 / Coin LCCI

## 中文题目

硬币。给定数量不限的硬币，币值为25分、10分、5分和1分，编写代码计算n分有几种表示法。(结果可能会很大，你需要将结果模上1000000007)

**示例 1：**

```
 输入：n = 5
 输出：2
 解释：有两种方式可以凑成总金额:
5=5
5=1+1+1+1+1
```

**示例 2：**

```
 输入：n = 10
 输出：4
 解释：有四种方式可以凑成总金额:
10=10
10=5+5
10=5+1+1+1+1+1
10=1+1+1+1+1+1+1+1+1+1
```

**说明：**

注意:

你可以假设：

- 0 <= n (总金额) <= 1000000

## English Statement

Given an infinite number of quarters (25 cents), dimes (10 cents), nickels (5 cents), and pennies (1 cent), write code to calculate the number of ways of representing n cents. (The result may be large, so you should return it modulo 1000000007)

**Example1:**

```
 Input: n = 5
 Output: 2
 Explanation: There are two ways:
5=5
5=1+1+1+1+1
```

**Example2:**

```
 Input: n = 10
 Output: 4
 Explanation: There are four ways:
10=10
10=5+5
10=5+1+1+1+1+1
10=1+1+1+1+1+1+1+1+1+1
```

**Notes:**

You can assume:

- 0 <= n <= 1000000

## Hints

- 试着把它分解成子问题。如果你在做改变，第一选择是什么？
- 如果你正在进行换零操作，不妨从决定需要多少个币值为25分的硬币开始。
- 一旦你决定用两个25分兑换98分，就需要弄清楚用5分、10分和1分兑换 48分有多少种方式。
- 分析你的算法。有重复性的工作吗？你能优化它吗？
- 试试制表法。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def waysToChange(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int waysToChange(int n) {
        
    }
};
```
