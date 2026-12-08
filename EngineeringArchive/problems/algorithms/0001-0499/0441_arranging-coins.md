---
id: "441"
slug: "arranging-coins"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","binary-search"]
ac_rate: 45.116057710103966
likes: 332
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/arranging-coins/"
leetcode_com_url: "https://leetcode.com/problems/arranging-coins/"
---

# 441. 排列硬币 / Arranging Coins

## 中文题目

你总共有 `n` 枚硬币，并计划将它们按阶梯状排列。对于一个由 `k` 行组成的阶梯，其第 `i` 行必须正好有 `i` 枚硬币。阶梯的最后一行 **可能** 是不完整的。

给你一个数字 `n` ，计算并返回可形成 **完整阶梯行** 的总行数。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/04/09/arrangecoins1-grid.jpg)

```
输入：n = 5
输出：2
解释：因为第三行不完整，所以返回 2 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/04/09/arrangecoins2-grid.jpg)

```
输入：n = 8
输出：3
解释：因为第四行不完整，所以返回 3 。
```

**提示：**

- `1 <= n <= 231 - 1`

## English Statement

You have `n` coins and you want to build a staircase with these coins. The staircase consists of `k` rows where the `ith` row has exactly `i` coins. The last row of the staircase **may be** incomplete.

Given the integer `n`, return *the number of **complete rows** of the staircase you will build*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/04/09/arrangecoins1-grid.jpg)

```
Input: n = 5
Output: 2
Explanation: Because the 3rd row is incomplete, we return 2.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/04/09/arrangecoins2-grid.jpg)

```
Input: n = 8
Output: 3
Explanation: Because the 4th row is incomplete, we return 3.
```

**Constraints:**

- `1 <= n <= 231 - 1`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def arrangeCoins(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int arrangeCoins(int n) {
        
    }
};
```
