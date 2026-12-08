---
id: "2110"
slug: "number-of-smooth-descent-periods-of-a-stock"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","two-pointers","dynamic-programming","sliding-window"]
ac_rate: 61.5121105871922
likes: 64
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-smooth-descent-periods-of-a-stock/"
leetcode_com_url: "https://leetcode.com/problems/number-of-smooth-descent-periods-of-a-stock/"
---

# 2110. 股票平滑下跌阶段的数目 / Number of Smooth Descent Periods of a Stock

## 中文题目

给你一个整数数组 `prices` ，表示一支股票的历史每日股价，其中 `prices[i]` 是这支股票第 `i` 天的价格。

一个 **平滑下降的阶段** 定义为：对于 **连续一天或者多天** ，每日股价都比 **前一日股价恰好少** `1` ，这个阶段第一天的股价没有限制。

请你返回 **平滑下降阶段** 的数目。

**示例 1：**

```
输入：prices = [3,2,1,4]
输出：7
解释：总共有 7 个平滑下降阶段：
[3], [2], [1], [4], [3,2], [2,1] 和 [3,2,1]
注意，仅一天按照定义也是平滑下降阶段。
```

**示例 2：**

```
输入：prices = [8,6,7,7]
输出：4
解释：总共有 4 个连续平滑下降阶段：[8], [6], [7] 和 [7]
由于 8 - 6 ≠ 1 ，所以 [8,6] 不是平滑下降阶段。
```

**示例 3：**

```
输入：prices = [1]
输出：1
解释：总共有 1 个平滑下降阶段：[1]
```

**提示：**

- `1 <= prices.length <= 105`
- `1 <= prices[i] <= 105`

## English Statement

You are given an integer array `prices` representing the daily price history of a stock, where `prices[i]` is the stock price on the `ith` day.

A **smooth descent period** of a stock consists of **one or more contiguous** days such that the price on each day is **lower** than the price on the **preceding day** by **exactly** `1`. The first day of the period is exempted from this rule.

Return *the number of **smooth descent periods***.

**Example 1:**

```
Input: prices = [3,2,1,4]
Output: 7
Explanation: There are 7 smooth descent periods:
[3], [2], [1], [4], [3,2], [2,1], and [3,2,1]
Note that a period with one day is a smooth descent period by the definition.
```

**Example 2:**

```
Input: prices = [8,6,7,7]
Output: 4
Explanation: There are 4 smooth descent periods: [8], [6], [7], and [7]
Note that [8,6] is not a smooth descent period as 8 - 6 ≠ 1.
```

**Example 3:**

```
Input: prices = [1]
Output: 1
Explanation: There is 1 smooth descent period: [1]
```

**Constraints:**

- `1 <= prices.length <= 105`
- `1 <= prices[i] <= 105`

## Hints

- Any array is a series of adjacent longest possible smooth descent periods. For example, \[5,3,2,1,7,6\] is \[5\] + \[3,2,1\] + \[7,6\].
- Think of a 2-pointer approach to traverse the array and find each longest possible period.
- Suppose you found the longest possible period with a length of k. How many periods are within that period? How can you count them quickly? Think of the formula to calculate the sum of 1, 2, 3, ..., k.

## Similar Questions

- [乘积小于 K 的子数组](https://leetcode.cn/problems/subarray-product-less-than-k/) (Medium)
- [有效子数组的数目](https://leetcode.cn/problems/number-of-valid-subarrays/) (Hard)
- [全 0 子数组的数目](https://leetcode.cn/problems/number-of-zero-filled-subarrays/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def getDescentPeriods(self, prices: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long getDescentPeriods(vector<int>& prices) {
        
    }
};
```
