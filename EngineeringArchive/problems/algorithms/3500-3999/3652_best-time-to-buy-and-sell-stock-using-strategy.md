---
id: "3652"
slug: "best-time-to-buy-and-sell-stock-using-strategy"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","prefix-sum","sliding-window"]
ac_rate: 53.43922435940397
likes: 56
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-using-strategy/"
leetcode_com_url: "https://leetcode.com/problems/best-time-to-buy-and-sell-stock-using-strategy/"
---

# 3652. 按策略买卖股票的最佳时机 / Best Time to Buy and Sell Stock using Strategy

## 中文题目

给你两个整数数组 `prices` 和 `strategy`，其中：

- `prices[i]` 表示第 `i` 天某股票的价格。
- `strategy[i]` 表示第 `i` 天的交易策略，其中：

  - `-1` 表示买入一单位股票。
  - `0` 表示持有股票。
  - `1` 表示卖出一单位股票。

同时给你一个 **偶数** 整数 `k`，你可以对 `strategy` 进行 **最多一次** 修改。一次修改包括：

- 选择 `strategy` 中恰好 `k` 个 **连续** 元素。
- 将前 `k / 2` 个元素设为 `0`（持有）。
- 将后 `k / 2` 个元素设为 `1`（卖出）。

**利润** 定义为所有天数中 `strategy[i] * prices[i]` 的 **总和** 。

返回你可以获得的 **最大** 可能利润。

**注意：** 没有预算或股票持有数量的限制，因此所有买入和卖出操作均可行，无需考虑过去的操作。

**示例 1：**

**输入：** prices = \[4,2,8\], strategy = \[-1,0,1\], k = 2

**输出：** 10

**解释：**

| 修改 | 策略 | 利润计算 | 利润 |
| --- | --- | --- | --- |
| 原始 | \[-1, 0, 1\] | (-1 × 4) + (0 × 2) + (1 × 8) = -4 + 0 + 8 | 4 |
| 修改 \[0, 1\] | \[0, 1, 1\] | (0 × 4) + (1 × 2) + (1 × 8) = 0 + 2 + 8 | 10 |
| 修改 \[1, 2\] | \[-1, 0, 1\] | (-1 × 4) + (0 × 2) + (1 × 8) = -4 + 0 + 8 | 4 |

因此，最大可能利润是 10，通过修改子数组 `[0, 1]` 实现。

**示例 2：**

**输入：** prices = \[5,4,3\], strategy = \[1,1,0\], k = 2

**输出：** 9

**解释：**

| 修改 | 策略 | 利润计算 | 利润 |
| --- | --- | --- | --- |
| 原始 | \[1, 1, 0\] | (1 × 5) + (1 × 4) + (0 × 3) = 5 + 4 + 0 | 9 |
| 修改 \[0, 1\] | \[0, 1, 0\] | (0 × 5) + (1 × 4) + (0 × 3) = 0 + 4 + 0 | 4 |
| 修改 \[1, 2\] | \[1, 0, 1\] | (1 × 5) + (0 × 4) + (1 × 3) = 5 + 0 + 3 | 8 |

因此，最大可能利润是 9，无需任何修改即可达成。

**提示：**

- `2 <= prices.length == strategy.length <= 105`
- `1 <= prices[i] <= 105`
- `-1 <= strategy[i] <= 1`
- `2 <= k <= prices.length`
- `k` 是偶数

## English Statement

You are given two integer arrays `prices` and `strategy`, where:

- `prices[i]` is the price of a given stock on the `ith` day.
- `strategy[i]` represents a trading action on the `ith` day, where:

  - `-1` indicates buying one unit of the stock.
  - `0` indicates holding the stock.
  - `1` indicates selling one unit of the stock.

You are also given an **even** integer `k`, and may perform **at most one** modification to `strategy`. A modification consists of:

- Selecting exactly `k` **consecutive** elements in `strategy`.
- Set the **first** `k / 2` elements to `0` (hold).
- Set the **last** `k / 2` elements to `1` (sell).

The **profit** is defined as the **sum** of `strategy[i] * prices[i]` across all days.

Return the **maximum** possible profit you can achieve.

**Note:** There are no constraints on budget or stock ownership, so all buy and sell operations are feasible regardless of past actions.

**Example 1:**

**Input:** prices = \[4,2,8\], strategy = \[-1,0,1\], k = 2

**Output:** 10

**Explanation:**

| Modification | Strategy | Profit Calculation | Profit |
| --- | --- | --- | --- |
| Original | \[-1, 0, 1\] | (-1 × 4) + (0 × 2) + (1 × 8) = -4 + 0 + 8 | 4 |
| Modify \[0, 1\] | \[0, 1, 1\] | (0 × 4) + (1 × 2) + (1 × 8) = 0 + 2 + 8 | 10 |
| Modify \[1, 2\] | \[-1, 0, 1\] | (-1 × 4) + (0 × 2) + (1 × 8) = -4 + 0 + 8 | 4 |

Thus, the maximum possible profit is 10, which is achieved by modifying the subarray `[0, 1]`​​​​​​​.

**Example 2:**

**Input:** prices = \[5,4,3\], strategy = \[1,1,0\], k = 2

**Output:** 9

**Explanation:**

| Modification | Strategy | Profit Calculation | Profit |
| --- | --- | --- | --- |
| Original | \[1, 1, 0\] | (1 × 5) + (1 × 4) + (0 × 3) = 5 + 4 + 0 | 9 |
| Modify \[0, 1\] | \[0, 1, 0\] | (0 × 5) + (1 × 4) + (0 × 3) = 0 + 4 + 0 | 4 |
| Modify \[1, 2\] | \[1, 0, 1\] | (1 × 5) + (0 × 4) + (1 × 3) = 5 + 0 + 3 | 8 |

Thus, the maximum possible profit is 9, which is achieved without any modification.

**Constraints:**

- `2 <= prices.length == strategy.length <= 105`
- `1 <= prices[i] <= 105`
- `-1 <= strategy[i] <= 1`
- `2 <= k <= prices.length`
- `k` is even

## Hints

- Use prefix sums to precompute the base profit and to get fast range queries (sums of `prices` and counts of each `strategy` value over any interval).
- Try every segment of length `k`: compute the profit delta caused by replacing that segment (using the prefix queries) and take the maximum of `base + delta`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxProfit(vector<int>& prices, vector<int>& strategy, int k) {
        
    }
};
```
