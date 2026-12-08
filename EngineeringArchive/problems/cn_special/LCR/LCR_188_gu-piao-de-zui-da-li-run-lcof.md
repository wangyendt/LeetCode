---
id: "LCR 188"
slug: "gu-piao-de-zui-da-li-run-lcof"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 62.51122977590825
likes: 387
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/gu-piao-de-zui-da-li-run-lcof/"
leetcode_com_url: "https://leetcode.com/problems/gu-piao-de-zui-da-li-run-lcof/"
---

# LCR 188. 买卖芯片的最佳时机

## 中文题目

数组 `prices` 记录了某芯片近期的交易价格，其中 `prices[i]` 表示的 `i` 天该芯片的价格。你只能选择 **某一天** 买入芯片，并选择在 **未来的某一个不同的日子** 卖出该芯片。请设计一个算法计算并返回你从这笔交易中能获取的最大利润。

如果你不能获取任何利润，返回 0。

**示例 1：**

```
输入：prices = [3, 6, 2, 9, 8, 5]
输出：7
解释：在第 3 天（芯片价格 = 2）买入，在第 4 天（芯片价格 = 9）卖出，最大利润 = 9 - 2 = 7。
```

**示例 2：**

```
输入：prices = [8, 12, 15, 7, 3, 10]
输出：7
解释：在第 5 天（芯片价格 = 3）买入，在第 6 天（芯片价格 = 10）卖出，最大利润 = 10 - 3 = 7。
```

**提示：**

- `0 <= prices.length <= 10^5`
- `0 <= prices[i] <= 10^4`

**注意：**本题与主站 121 题相同：[https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def bestTiming(self, prices: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int bestTiming(vector<int>& prices) {
        
    }
};
```
