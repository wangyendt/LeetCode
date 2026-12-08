---
id: "901"
slug: "online-stock-span"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","design","data-stream","monotonic-stack"]
ac_rate: 64.50976426927849
likes: 532
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/online-stock-span/"
leetcode_com_url: "https://leetcode.com/problems/online-stock-span/"
---

# 901. 股票价格跨度 / Online Stock Span

## 中文题目

设计一种算法，收集某支股票的每日价格报价，并返回该股票当前日期的 **价格跨度**。

股票在某一天的 **价格跨度** 是指：从当天开始向前，连续的股票价格小于或等于当天价格的最大天数。

- 例如，如果股票过去四天的价格为 `[7,2,1,2]`，今天的价格为 `2`，那么今天的价格跨度为 `4`，因为从今天开始向前，有连续 4 天的股票价格小于或等于 2。
- 同样，如果股票过去四天的价格为 `[7,34,1,2]`，今天的价格为 `8`，那么今天的价格跨度为 `3`，因为从今天开始向前，有连续 3 天的股票价格小于或等于 8。

实现 `StockSpanner` 类：

- `StockSpanner()` 初始化该类的对象。
- `int next(int price)` 给定今天的股票价格 `price`，返回今天股票价格的 **价格跨度**。

**示例 1：**

```
输入
["StockSpanner", "next", "next", "next", "next", "next", "next", "next"]
[[], [100], [80], [60], [70], [60], [75], [85]]
输出
[null, 1, 1, 1, 2, 1, 4, 6]

解释
StockSpanner stockSpanner = new StockSpanner();
stockSpanner.next(100); // 返回 1
stockSpanner.next(80);  // 返回 1
stockSpanner.next(60);  // 返回 1
stockSpanner.next(70);  // 返回 2
stockSpanner.next(60);  // 返回 1
stockSpanner.next(75);  // 返回 4，因为包含今天在内的最后 4 天的价格都小于或等于今天的价格 75。
stockSpanner.next(85);  // 返回 6
```

**约束条件：**

- `1 <= price <= 105`
- 最多会调用 `104` 次 `next`。

## English Statement

Design an algorithm that collects daily price quotes for some stock and returns **the span** of that stock's price for the current day.

The **span** of the stock's price in one day is the maximum number of consecutive days (starting from that day and going backward) for which the stock price was less than or equal to the price of that day.

- For example, if the prices of the stock in the last four days are `[7,2,1,2]` and the price of the stock today is 2, then the span of today is 4 because starting from today, the price of the stock was less than or equal to 2 for 4 consecutive days.
- Also, if the prices of the stock in the last four days is `[7,34,1,2]` and the price of the stock today is `8`, then the span of today is `3` because starting from today, the price of the stock was less than or equal `8` for `3` consecutive days.

Implement the `StockSpanner` class:

- `StockSpanner()` Initializes the object of the class.
- `int next(int price)` Returns the **span** of the stock's price given that today's price is `price`.

**Example 1:**

```
Input
["StockSpanner", "next", "next", "next", "next", "next", "next", "next"]
[[], [100], [80], [60], [70], [60], [75], [85]]
Output
[null, 1, 1, 1, 2, 1, 4, 6]

Explanation
StockSpanner stockSpanner = new StockSpanner();
stockSpanner.next(100); // return 1
stockSpanner.next(80);  // return 1
stockSpanner.next(60);  // return 1
stockSpanner.next(70);  // return 2
stockSpanner.next(60);  // return 1
stockSpanner.next(75);  // return 4, because the last 4 prices (including today's price of 75) were less than or equal to today's price.
stockSpanner.next(85);  // return 6
```

**Constraints:**

- `1 <= price <= 105`
- At most `104` calls will be made to `next`.

## Hints

_No hints available._

## Similar Questions

- [每日温度](https://leetcode.cn/problems/daily-temperatures/) (Medium)

## Python3 Starter Code

```python
class StockSpanner:

    def __init__(self):
        

    def next(self, price: int) -> int:
        


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)
```

## C++ Starter Code

```cpp
class StockSpanner {
public:
    StockSpanner() {
        
    }
    
    int next(int price) {
        
    }
};

/**
 * Your StockSpanner object will be instantiated and called as such:
 * StockSpanner* obj = new StockSpanner();
 * int param_1 = obj->next(price);
 */
```
