---
id: "3573"
slug: "best-time-to-buy-and-sell-stock-v"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 63.00983248361253
likes: 43
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-v/"
leetcode_com_url: "https://leetcode.com/problems/best-time-to-buy-and-sell-stock-v/"
---

# 3573. 买卖股票的最佳时机 V / Best Time to Buy and Sell Stock V

## 中文题目

给你一个整数数组 `prices`，其中 `prices[i]` 是第 `i` 天股票的价格（美元），以及一个整数 `k`。

你最多可以进行 `k` 笔交易，每笔交易可以是以下任一类型：

- **普通交易**：在第 `i` 天买入，然后在之后的第 `j` 天卖出，其中 `i < j`。你的利润是 `prices[j] - prices[i]`。
- **做空交易**：在第 `i` 天卖出，然后在之后的第 `j` 天买回，其中 `i < j`。你的利润是 `prices[i] - prices[j]`。

**注意**：你必须在开始下一笔交易之前完成当前交易。此外，你不能在已经进行买入或卖出操作的同一天再次进行买入或卖出操作。

通过进行 **最多** `k` 笔交易，返回你可以获得的最大总利润。

**示例 1:**

**输入:** prices = \[1,7,9,8,2\], k = 2

**输出:** 14

**解释:**

我们可以通过 2 笔交易获得 14 美元的利润：

- 一笔普通交易：第 0 天以 1 美元买入，第 2 天以 9 美元卖出。
- 一笔做空交易：第 3 天以 8 美元卖出，第 4 天以 2 美元买回。

**示例 2:**

**输入:** prices = \[12,16,19,19,8,1,19,13,9\], k = 3

**输出:** 36

**解释:**

我们可以通过 3 笔交易获得 36 美元的利润：

- 一笔普通交易：第 0 天以 12 美元买入，第 2 天以 19 美元卖出。
- 一笔做空交易：第 3 天以 19 美元卖出，第 4 天以 8 美元买回。
- 一笔普通交易：第 5 天以 1 美元买入，第 6 天以 19 美元卖出。

**提示:**

- `2 <= prices.length <= 103`
- `1 <= prices[i] <= 109`
- `1 <= k <= prices.length / 2`

## English Statement

You are given an integer array `prices` where `prices[i]` is the price of a stock in dollars on the `ith` day, and an integer `k`.

You are allowed to make at most `k` transactions, where each transaction can be either of the following:

- **Normal transaction**: Buy on day `i`, then sell on a later day `j` where `i < j`. You profit `prices[j] - prices[i]`.
- **Short selling transaction**: Sell on day `i`, then buy back on a later day `j` where `i < j`. You profit `prices[i] - prices[j]`.

**Note** that you must complete each transaction before starting another. Additionally, you can't buy or sell on the same day you are selling or buying back as part of a previous transaction.

Return the **maximum** total profit you can earn by making **at most** `k` transactions.

**Example 1:**

**Input:** prices = \[1,7,9,8,2\], k = 2

**Output:** 14

**Explanation:**

We can make $14 of profit through 2 transactions:

- A normal transaction: buy the stock on day 0 for $1 then sell it on day 2 for $9.
- A short selling transaction: sell the stock on day 3 for $8 then buy back on day 4 for $2.

**Example 2:**

**Input:** prices = \[12,16,19,19,8,1,19,13,9\], k = 3

**Output:** 36

**Explanation:**

We can make $36 of profit through 3 transactions:

- A normal transaction: buy the stock on day 0 for $12 then sell it on day 2 for $19.
- A short selling transaction: sell the stock on day 3 for $19 then buy back on day 4 for $8.
- A normal transaction: buy the stock on day 5 for $1 then sell it on day 6 for $19.

**Constraints:**

- `2 <= prices.length <= 103`
- `1 <= prices[i] <= 109`
- `1 <= k <= prices.length / 2`

## Hints

- Use dynamic programming.
- Keep the following states: `idx`, `transactionsDone`, `transactionType`, `isTransactionRunning`.
- Transactions transition from completed -> running and from running -> completed.

## Similar Questions

- [买卖股票的最佳时机](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maximumProfit(self, prices: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumProfit(vector<int>& prices, int k) {
        
    }
};
```
