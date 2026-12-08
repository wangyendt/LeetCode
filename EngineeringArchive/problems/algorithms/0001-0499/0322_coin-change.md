---
id: "322"
slug: "coin-change"
difficulty: "Medium"
category: "Algorithms"
tags: ["breadth-first-search","array","dynamic-programming","knapsack-problem","complete-knapsack"]
ac_rate: 53.728541458460974
likes: 3325
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/coin-change/"
leetcode_com_url: "https://leetcode.com/problems/coin-change/"
---

# 322. 零钱兑换 / Coin Change

## 中文题目

给你一个整数数组 `coins` ，表示不同面额的硬币；以及一个整数 `amount`，表示总金额。

计算并返回可以凑成总金额所需的 **最少** 的硬币个数。如果没有任何一种硬币组合能组成总金额，返回 -1 。

你可以认为每种硬币的数量是无限的。

**示例 1：**

```
输入：coins = [1, 2, 5], amount = 11
输出：3 
解释：11 = 5 + 5 + 1
```

**示例 2：**

```
输入：coins = [2], amount = 3
输出：-1
```

**示例 3：**

```
输入：coins = [1], amount = 0
输出：0
```

**提示：**

- `1 <= coins.length <= 12`
- `1 <= coins[i] <= 231 - 1`
- `0 <= amount <= 104`

## English Statement

You are given an integer array `coins` representing coins of different denominations and an integer `amount` representing a total amount of money.

Return the **fewest** number of coins that you need to make up that amount. If that amount of money cannot be made up by any combination of the coins, return -1.

You may assume that you have an infinite number of each kind of coin.

**Example 1:**

```
Input: coins = [1,2,5], amount = 11
Output: 3
Explanation: 11 = 5 + 5 + 1
```

**Example 2:**

```
Input: coins = [2], amount = 3
Output: -1
```

**Example 3:**

```
Input: coins = [1], amount = 0
Output: 0
```

**Constraints:**

- `1 <= coins.length <= 12`
- `1 <= coins[i] <= 231 - 1`
- `0 <= amount <= 104`

## Hints

_No hints available._

## Similar Questions

- [最低票价](https://leetcode.cn/problems/minimum-cost-for-tickets/) (Medium)
- [从栈中取出 K 个硬币的最大面值和](https://leetcode.cn/problems/maximum-value-of-k-coins-from-piles/) (Hard)
- [转化时间需要的最少操作数](https://leetcode.cn/problems/minimum-number-of-operations-to-convert-time/) (Easy)
- [拆分数组的最小代价](https://leetcode.cn/problems/minimum-cost-to-split-an-array/) (Hard)
- [和带限制的子多重集合的数目](https://leetcode.cn/problems/count-of-sub-multisets-with-bounded-sum/) (Hard)
- [和为目标值的最长子序列的长度](https://leetcode.cn/problems/length-of-the-longest-subsequence-that-sums-to-target/) (Medium)
- [需要添加的硬币的最小数量](https://leetcode.cn/problems/minimum-number-of-coins-to-be-added/) (Medium)
- [最贵的无法购买的商品](https://leetcode.cn/problems/most-expensive-item-that-can-not-be-bought/) (Medium)
- [硬币面值还原](https://leetcode.cn/problems/inverse-coin-change/) (Medium)
- [得到恰好 N 分的最少天数](https://leetcode.cn/problems/minimum-days-to-score-exactly-n-points/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int coinChange(vector<int>& coins, int amount) {
        
    }
};
```
