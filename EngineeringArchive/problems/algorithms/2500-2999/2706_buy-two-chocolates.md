---
id: "2706"
slug: "buy-two-chocolates"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 75.72452477407292
likes: 57
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/buy-two-chocolates/"
leetcode_com_url: "https://leetcode.com/problems/buy-two-chocolates/"
---

# 2706. 购买两块巧克力 / Buy Two Chocolates

## 中文题目

给你一个整数数组 `prices` ，它表示一个商店里若干巧克力的价格。同时给你一个整数 `money` ，表示你一开始拥有的钱数。

你必须购买 **恰好** 两块巧克力，而且剩余的钱数必须是 **非负数** 。同时你想最小化购买两块巧克力的总花费。

请你返回在购买两块巧克力后，最多能剩下多少钱。如果购买任意两块巧克力都超过了你拥有的钱，请你返回 `money` 。注意剩余钱数必须是非负数。

**示例 1：**

```
输入：prices = [1,2,2], money = 3
输出：0
解释：分别购买价格为 1 和 2 的巧克力。你剩下 3 - 3 = 0 块钱。所以我们返回 0 。
```

**示例 2：**

```
输入：prices = [3,2,3], money = 3
输出：3
解释：购买任意 2 块巧克力都会超过你拥有的钱数，所以我们返回 3 。
```

**提示：**

- `2 <= prices.length <= 50`
- `1 <= prices[i] <= 100`
- `1 <= money <= 100`

## English Statement

You are given an integer array `prices` representing the prices of various chocolates in a store. You are also given a single integer `money`, which represents your initial amount of money.

You must buy **exactly** two chocolates in such a way that you still have some **non-negative** leftover money. You would like to minimize the sum of the prices of the two chocolates you buy.

Return *the amount of money you will have leftover after buying the two chocolates*. If there is no way for you to buy two chocolates without ending up in debt, return `money`. Note that the leftover must be non-negative.

**Example 1:**

```
Input: prices = [1,2,2], money = 3
Output: 0
Explanation: Purchase the chocolates priced at 1 and 2 units respectively. You will have 3 - 3 = 0 units of money afterwards. Thus, we return 0.
```

**Example 2:**

```
Input: prices = [3,2,3], money = 3
Output: 3
Explanation: You cannot buy 2 chocolates without going in debt, so we return 3.
```

**Constraints:**

- `2 <= prices.length <= 50`
- `1 <= prices[i] <= 100`
- `1 <= money <= 100`

## Hints

- Sort the array and check if the money is more than or equal to the sum of the two cheapest elements.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int buyChoco(vector<int>& prices, int money) {
        
    }
};
```
