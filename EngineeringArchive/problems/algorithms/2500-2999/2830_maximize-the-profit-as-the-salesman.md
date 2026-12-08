---
id: "2830"
slug: "maximize-the-profit-as-the-salesman"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","binary-search","dynamic-programming","sorting"]
ac_rate: 46.21152715153892
likes: 61
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-the-profit-as-the-salesman/"
leetcode_com_url: "https://leetcode.com/problems/maximize-the-profit-as-the-salesman/"
---

# 2830. 销售利润最大化 / Maximize the Profit as the Salesman

## 中文题目

给你一个整数 `n` 表示数轴上的房屋数量，编号从 `0` 到 `n - 1` 。

另给你一个二维整数数组 `offers` ，其中 `offers[i] = [starti, endi, goldi]` 表示第 `i` 个买家想要以 `goldi` 枚金币的价格购买从 `starti` 到 `endi` 的所有房屋。

作为一名销售，你需要有策略地选择并销售房屋使自己的收入最大化。

返回你可以赚取的金币的最大数目。

**注意** 同一所房屋不能卖给不同的买家，并且允许保留一些房屋不进行出售。

**示例 1：**

```
输入：n = 5, offers = [[0,0,1],[0,2,2],[1,3,2]]
输出：3
解释：
有 5 所房屋，编号从 0 到 4 ，共有 3 个购买要约。
将位于 [0,0] 范围内的房屋以 1 金币的价格出售给第 1 位买家，并将位于 [1,3] 范围内的房屋以 2 金币的价格出售给第 3 位买家。
可以证明我们最多只能获得 3 枚金币。
```

**示例 2：**

```
输入：n = 5, offers = [[0,0,1],[0,2,10],[1,3,2]]
输出：10
解释：有 5 所房屋，编号从 0 到 4 ，共有 3 个购买要约。
将位于 [0,2] 范围内的房屋以 10 金币的价格出售给第 2 位买家。
可以证明我们最多只能获得 10 枚金币。
```

**提示：**

- `1 <= n <= 105`
- `1 <= offers.length <= 105`
- `offers[i].length == 3`
- `0 <= starti <= endi <= n - 1`
- `1 <= goldi <= 103`

## English Statement

You are given an integer `n` representing the number of houses on a number line, numbered from `0` to `n - 1`.

Additionally, you are given a 2D integer array `offers` where `offers[i] = [starti, endi, goldi]`, indicating that `ith` buyer wants to buy all the houses from `starti` to `endi` for `goldi` amount of gold.

As a salesman, your goal is to **maximize** your earnings by strategically selecting and selling houses to buyers.

Return *the maximum amount of gold you can earn*.

**Note** that different buyers can't buy the same house, and some houses may remain unsold.

**Example 1:**

```
Input: n = 5, offers = [[0,0,1],[0,2,2],[1,3,2]]
Output: 3
Explanation: There are 5 houses numbered from 0 to 4 and there are 3 purchase offers.
We sell houses in the range [0,0] to 1st buyer for 1 gold and houses in the range [1,3] to 3rd buyer for 2 golds.
It can be proven that 3 is the maximum amount of gold we can achieve.
```

**Example 2:**

```
Input: n = 5, offers = [[0,0,1],[0,2,10],[1,3,2]]
Output: 10
Explanation: There are 5 houses numbered from 0 to 4 and there are 3 purchase offers.
We sell houses in the range [0,2] to 2nd buyer for 10 golds.
It can be proven that 10 is the maximum amount of gold we can achieve.
```

**Constraints:**

- `1 <= n <= 105`
- `1 <= offers.length <= 105`
- `offers[i].length == 3`
- `0 <= starti <= endi <= n - 1`
- `1 <= goldi <= 103`

## Hints

- The intended solution uses a dynamic programming approach to solve the problem.
- Sort the array offers by `starti`.
- Let `dp[i]` = { the maximum amount of gold if the sold houses are in the range `[0 … i]` }.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximizeTheProfit(self, n: int, offers: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximizeTheProfit(int n, vector<vector<int>>& offers) {
        
    }
};
```
