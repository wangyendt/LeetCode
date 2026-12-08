---
id: "2412"
slug: "minimum-money-required-before-transactions"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 61.03930477744938
likes: 90
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-money-required-before-transactions/"
leetcode_com_url: "https://leetcode.com/problems/minimum-money-required-before-transactions/"
---

# 2412. 完成所有交易的初始最少钱数 / Minimum Money Required Before Transactions

## 中文题目

给你一个下标从 **0** 开始的二维整数数组 `transactions`，其中`transactions[i] = [costi, cashbacki]` 。

数组描述了若干笔交易。其中每笔交易必须以 **某种顺序** 恰好完成一次。在任意一个时刻，你有一定数目的钱 `money` ，为了完成交易 `i` ，`money >= costi` 这个条件必须为真。执行交易后，你的钱数 `money` 变成 `money - costi + cashbacki`<sub> </sub>。

请你返回 **任意一种** 交易顺序下，你都能完成所有交易的最少钱数 `money` 是多少。

**示例 1：**

```
输入：transactions = [[2,1],[5,0],[4,2]]
输出：10
解释：
刚开始 money = 10 ，交易可以以任意顺序进行。
可以证明如果 money < 10 ，那么某些交易无法进行。
```

**示例 2：**

```
输入：transactions = [[3,0],[0,3]]
输出：3
解释：
- 如果交易执行的顺序是 [[3,0],[0,3]] ，完成所有交易需要的最少钱数是 3 。
- 如果交易执行的顺序是 [[0,3],[3,0]] ，完成所有交易需要的最少钱数是 0 。
所以，刚开始钱数为 3 ，任意顺序下交易都可以全部完成。
```

**提示：**

- `1 <= transactions.length <= 105`
- `transactions[i].length == 2`
- `0 <= costi, cashbacki <= 109`

## English Statement

You are given a **0-indexed** 2D integer array `transactions`, where `transactions[i] = [costi, cashbacki]`.

The array describes transactions, where each transaction must be completed exactly once in **some order**. At any given moment, you have a certain amount of `money`. In order to complete transaction `i`, `money >= costi` must hold true. After performing a transaction, `money` becomes `money - costi + cashbacki`.

Return *the minimum amount of* `money` *required before any transaction so that all of the transactions can be completed **regardless of the order** of the transactions.*

**Example 1:**

```
Input: transactions = [[2,1],[5,0],[4,2]]
Output: 10
Explanation:
Starting with money = 10, the transactions can be performed in any order.
It can be shown that starting with money < 10 will fail to complete all transactions in some order.
```

**Example 2:**

```
Input: transactions = [[3,0],[0,3]]
Output: 3
Explanation:
- If transactions are in the order [[3,0],[0,3]], the minimum money required to complete the transactions is 3.
- If transactions are in the order [[0,3],[3,0]], the minimum money required to complete the transactions is 0.
Thus, starting with money = 3, the transactions can be performed in any order.
```

**Constraints:**

- `1 <= transactions.length <= 105`
- `transactions[i].length == 2`
- `0 <= costi, cashbacki <= 109`

## Hints

- Split transactions that have cashback greater or equal to cost apart from transactions that have cashback less than cost. You will always **earn** money in the first scenario.
- For transactions that have cashback greater or equal to cost, sort them by cost in descending order.
- For transactions that have cashback less than cost, sort them by cashback in ascending order.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumMoney(self, transactions: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minimumMoney(vector<vector<int>>& transactions) {
        
    }
};
```
