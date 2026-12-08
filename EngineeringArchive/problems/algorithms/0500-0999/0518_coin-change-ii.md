---
id: "518"
slug: "coin-change-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","knapsack-problem","complete-knapsack"]
ac_rate: 64.95653603224902
likes: 1516
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/coin-change-ii/"
leetcode_com_url: "https://leetcode.com/problems/coin-change-ii/"
---

# 518. 零钱兑换 II / Coin Change II

## 中文题目

给你一个整数数组 `coins` 表示不同面额的硬币，另给一个整数 `amount` 表示总金额。

请你计算并返回可以凑成总金额的硬币组合数。如果任何硬币组合都无法凑出总金额，返回 `0` 。

假设每一种面额的硬币有无限个。

题目数据 **保证** **最终** 结果符合 **32 位** 带符号整数。

**示例 1：**

```
输入：amount = 5, coins = [1, 2, 5]
输出：4
解释：有四种方式可以凑成总金额：
5=5
5=2+2+1
5=2+1+1+1
5=1+1+1+1+1
```

**示例 2：**

```
输入：amount = 3, coins = [2]
输出：0
解释：只用面额 2 的硬币不能凑成总金额 3 。
```

**示例 3：**

```
输入：amount = 10, coins = [10] 
输出：1
```

**提示：**

- `1 <= coins.length <= 300`
- `1 <= coins[i] <= 5000`
- `coins` 中的所有值 **互不相同**
- `0 <= amount <= 5000`

## English Statement

You are given an integer array `coins` representing coins of different denominations and an integer `amount` representing a total amount of money.

Return *the number of combinations that make up that amount*. If that amount of money cannot be made up by any combination of the coins, return `0`.

You may assume that you have an infinite number of each kind of coin.

The **final** answer is **guaranteed** to fit into a signed **32-bit** integer.

**Example 1:**

```
Input: amount = 5, coins = [1,2,5]
Output: 4
Explanation: there are four ways to make up the amount:
5=5
5=2+2+1
5=2+1+1+1
5=1+1+1+1+1
```

**Example 2:**

```
Input: amount = 3, coins = [2]
Output: 0
Explanation: the amount of 3 cannot be made up just with coins of 2.
```

**Example 3:**

```
Input: amount = 10, coins = [10]
Output: 1
```

**Constraints:**

- `1 <= coins.length <= 300`
- `1 <= coins[i] <= 5000`
- All the values of `coins` are **unique**.
- `0 <= amount <= 5000`

## Hints

_No hints available._

## Similar Questions

- [从栈中取出 K 个硬币的最大面值和](https://leetcode.cn/problems/maximum-value-of-k-coins-from-piles/) (Hard)
- [获得分数的方法数](https://leetcode.cn/problems/number-of-ways-to-earn-points/) (Hard)
- [和带限制的子多重集合的数目](https://leetcode.cn/problems/count-of-sub-multisets-with-bounded-sum/) (Hard)
- [和为目标值的最长子序列的长度](https://leetcode.cn/problems/length-of-the-longest-subsequence-that-sums-to-target/) (Medium)
- [达到总和的方法数量](https://leetcode.cn/problems/the-number-of-ways-to-make-the-sum/) (Medium)
- [硬币面值还原](https://leetcode.cn/problems/inverse-coin-change/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int change(int amount, vector<int>& coins) {
        
    }
};
```
