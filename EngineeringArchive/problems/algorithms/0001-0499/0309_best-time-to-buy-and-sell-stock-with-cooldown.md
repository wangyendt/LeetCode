---
id: "309"
slug: "best-time-to-buy-and-sell-stock-with-cooldown"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 65.63380533132593
likes: 1947
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-with-cooldown/"
leetcode_com_url: "https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/"
---

# 309. 买卖股票的最佳时机含冷冻期 / Best Time to Buy and Sell Stock with Cooldown

## 中文题目

给定一个整数数组`prices`，其中第  `prices[i]` 表示第 `i` 天的股票价格 。​

设计一个算法计算出最大利润。在满足以下约束条件下，你可以尽可能地完成更多的交易（多次买卖一支股票）:

- 卖出股票后，你无法在第二天买入股票 (即冷冻期为 1 天)。

**注意：**你不能同时参与多笔交易（你必须在再次购买前出售掉之前的股票）。

**示例 1:**

```
输入: prices = [1,2,3,0,2]
输出: 3 
解释: 对应的交易状态为: [买入, 卖出, 冷冻期, 买入, 卖出]
```

**示例 2:**

```
输入: prices = [1]
输出: 0
```

**提示：**

- `1 <= prices.length <= 5000`
- `0 <= prices[i] <= 1000`

## English Statement

You are given an array `prices` where `prices[i]` is the price of a given stock on the `ith` day.

Find the maximum profit you can achieve. You may complete as many transactions as you like (i.e., buy one and sell one share of the stock multiple times) with the following restrictions:

- After you sell your stock, you cannot buy stock on the next day (i.e., cooldown one day).

**Note:** You may not engage in multiple transactions simultaneously (i.e., you must sell the stock before you buy again).

**Example 1:**

```
Input: prices = [1,2,3,0,2]
Output: 3
Explanation: transactions = [buy, sell, cooldown, buy, sell]
```

**Example 2:**

```
Input: prices = [1]
Output: 0
```

**Constraints:**

- `1 <= prices.length <= 5000`
- `0 <= prices[i] <= 1000`

## Hints

_No hints available._

## Similar Questions

- [买卖股票的最佳时机](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/) (Easy)
- [买卖股票的最佳时机 II](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-ii/) (Medium)
- [买卖股票的最佳时机含冷冻期 II](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-with-cooldown-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxProfit(vector<int>& prices) {
        
    }
};
```
