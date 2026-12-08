---
id: "3562"
slug: "maximum-profit-from-trading-stocks-with-discounts"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","array","dynamic-programming"]
ac_rate: 59.24726207002931
likes: 41
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-profit-from-trading-stocks-with-discounts/"
leetcode_com_url: "https://leetcode.com/problems/maximum-profit-from-trading-stocks-with-discounts/"
---

# 3562. 折扣价交易股票的最大利润 / Maximum Profit from Trading Stocks with Discounts

## 中文题目

给你一个整数 `n`，表示公司中员工的数量。每位员工都分配了一个从 1 到 `n` 的唯一 ID ，其中员工 1 是 CEO，是每一个员工的直接或间接上司。另给你两个下标从 **1** 开始的整数数组 `present` 和 `future`，两个数组的长度均为 `n`，具体定义如下：

- `present[i]` 表示第 `i` 位员工今天可以购买股票的 **当前价格** 。
- `future[i]` 表示第 `i` 位员工明天可以卖出股票的 **预期价格** 。

公司的层级关系由二维整数数组 `hierarchy` 表示，其中 `hierarchy[i] = [ui, vi]` 表示员工 `ui` 是员工 `vi` 的直属上司。

此外，再给你一个整数 `budget`，表示可用于投资的总预算。

公司有一项折扣政策：如果某位员工的直属上司购买了公司的股票，那么该员工可以以 **半价** 购买股票（即 `floor(present[v] / 2)`）。

请返回在不超过给定预算的情况下可以获得的 **最大利润** 。

**注意：**

- 每只股票最多只能购买一次。
- 不能使用股票未来的收益来增加投资预算，购买只能依赖于 `budget`。

**示例 1：**

**输入：** n = 2, present = \[1,2\], future = \[4,3\], hierarchy = \[\[1,2\]\], budget = 3

**输出：** 5

**解释：**

![](https://pic.leetcode.cn/1748074339-Jgupjx-screenshot-2025-04-10-at-053641.png)

- 员工 1 以价格 1 购买股票，获得利润 `4 - 1 = 3`。
- 由于员工 1 是员工 2 的直属上司，员工 2 可以以折扣价 `floor(2 / 2) = 1` 购买股票。
- 员工 2 以价格 1 购买股票，获得利润 `3 - 1 = 2`。
- 总购买成本为 `1 + 1 = 2 <= budget`，因此最大总利润为 `3 + 2 = 5`。

**示例 2：**

**输入：** n = 2, present = \[3,4\], future = \[5,8\], hierarchy = \[\[1,2\]\], budget = 4

**输出：** 4

**解释：**

![](https://pic.leetcode.cn/1748074339-Jgupjx-screenshot-2025-04-10-at-053641.png)

- 员工 2 以价格 4 购买股票，获得利润 `8 - 4 = 4`。
- 由于两位员工无法同时购买，最大利润为 4。

**示例 3：**

**输入：** n = 3, present = \[4,6,8\], future = \[7,9,11\], hierarchy = \[\[1,2\],\[1,3\]\], budget = 10

**输出：** 10

**解释：**

![](https://pic.leetcode.cn/1748074339-BkQeTc-image.png)

- 员工 1 以价格 4 购买股票，获得利润 `7 - 4 = 3`。
- 员工 3 可获得折扣价 `floor(8 / 2) = 4`，获得利润 `11 - 4 = 7`。
- 员工 1 和员工 3 的总购买成本为 `4 + 4 = 8 <= budget`，因此最大总利润为 `3 + 7 = 10`。

**示例 4：**

**输入：** n = 3, present = \[5,2,3\], future = \[8,5,6\], hierarchy = \[\[1,2\],\[2,3\]\], budget = 7

**输出：** 12

**解释：**

![](https://pic.leetcode.cn/1748074339-XmAKtD-screenshot-2025-04-10-at-054114.png)

- 员工 1 以价格 5 购买股票，获得利润 `8 - 5 = 3`。
- 员工 2 可获得折扣价 `floor(2 / 2) = 1`，获得利润 `5 - 1 = 4`。
- 员工 3 可获得折扣价 `floor(3 / 2) = 1`，获得利润 `6 - 1 = 5`。
- 总成本为 `5 + 1 + 1 = 7 <= budget`，因此最大总利润为 `3 + 4 + 5 = 12`。

**提示：**

- `1 <= n <= 160`
- `present.length, future.length == n`
- `1 <= present[i], future[i] <= 50`
- `hierarchy.length == n - 1`
- `hierarchy[i] == [ui, vi]`
- `1 <= ui, vi <= n`
- `ui != vi`
- `1 <= budget <= 160`
- 没有重复的边。
- 员工 1 是所有员工的直接或间接上司。
- 输入的图 `hierarchy` 保证 **无环** 。

## English Statement

You are given an integer `n`, representing the number of employees in a company. Each employee is assigned a unique ID from 1 to `n`, and employee 1 is the CEO, is the direct or indirect boss of every employee. You are given two **1-based** integer arrays, `present` and `future`, each of length `n`, where:

- `present[i]` represents the **current** price at which the `ith` employee can buy a stock today.
- `future[i]` represents the **expected** price at which the `ith` employee can sell the stock tomorrow.

The company's hierarchy is represented by a 2D integer array `hierarchy`, where `hierarchy[i] = [ui, vi]` means that employee `ui` is the direct boss of employee `vi`.

Additionally, you have an integer `budget` representing the total funds available for investment.

However, the company has a discount policy: if an employee's direct boss purchases their own stock, then the employee can buy their stock at **half** the original price (`floor(present[v] / 2)`).

Return the **maximum** profit that can be achieved without exceeding the given budget.

**Note:**

- You may buy each stock at most **once**.
- You **cannot** use any profit earned from future stock prices to fund additional investments and must buy only from `budget`.

**Example 1:**

**Input:** n = 2, present = \[1,2\], future = \[4,3\], hierarchy = \[\[1,2\]\], budget = 3

**Output:** 5

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/09/screenshot-2025-04-10-at-053641.png)

- Employee 1 buys the stock at price 1 and earns a profit of `4 - 1 = 3`.
- Since Employee 1 is the direct boss of Employee 2, Employee 2 gets a discounted price of `floor(2 / 2) = 1`.
- Employee 2 buys the stock at price 1 and earns a profit of `3 - 1 = 2`.
- The total buying cost is `1 + 1 = 2 <= budget`. Thus, the maximum total profit achieved is `3 + 2 = 5`.

**Example 2:**

**Input:** n = 2, present = \[3,4\], future = \[5,8\], hierarchy = \[\[1,2\]\], budget = 4

**Output:** 4

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/09/screenshot-2025-04-10-at-053641.png)

- Employee 2 buys the stock at price 4 and earns a profit of `8 - 4 = 4`.
- Since both employees cannot buy together, the maximum profit is 4.

**Example 3:**

**Input:** n = 3, present = \[4,6,8\], future = \[7,9,11\], hierarchy = \[\[1,2\],\[1,3\]\], budget = 10

**Output:** 10

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/09/image.png)

- Employee 1 buys the stock at price 4 and earns a profit of `7 - 4 = 3`.
- Employee 3 would get a discounted price of `floor(8 / 2) = 4` and earns a profit of `11 - 4 = 7`.
- Employee 1 and Employee 3 buy their stocks at a total cost of `4 + 4 = 8 <= budget`. Thus, the maximum total profit achieved is `3 + 7 = 10`.

**Example 4:**

**Input:** n = 3, present = \[5,2,3\], future = \[8,5,6\], hierarchy = \[\[1,2\],\[2,3\]\], budget = 7

**Output:** 12

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/09/screenshot-2025-04-10-at-054114.png)

- Employee 1 buys the stock at price 5 and earns a profit of `8 - 5 = 3`.
- Employee 2 would get a discounted price of `floor(2 / 2) = 1` and earns a profit of `5 - 1 = 4`.
- Employee 3 would get a discounted price of `floor(3 / 2) = 1` and earns a profit of `6 - 1 = 5`.
- The total cost becomes `5 + 1 + 1 = 7 <= budget`. Thus, the maximum total profit achieved is `3 + 4 + 5 = 12`.

**Constraints:**

- `1 <= n <= 160`
- `present.length, future.length == n`
- `1 <= present[i], future[i] <= 50`
- `hierarchy.length == n - 1`
- `hierarchy[i] == [ui, vi]`
- `1 <= ui, vi <= n`
- `ui != vi`
- `1 <= budget <= 160`
- There are no duplicate edges.
- Employee 1 is the direct or indirect boss of every employee.
- The input graph ` hierarchy  `is **guaranteed** to have no cycles.

## Hints

- - Compute `max_profit[u]` and `max_profit1[u]` for each node `u`
- - `max_profit[u]` = maximum profit in the subtree of `u` assuming the parent of `u` has not bought the stock
- - `max_profit1[u]` = maximum profit in the subtree of `u` assuming the parent of `u` has bought the stock
- For each node `u`, consider two cases:
- Buy the stock for `u` (at `present[u]` price if parent did not buy, or at `floor(present[u]/2)` if parent bought), then add the best `max_profit1` values of its children
- Skip buying for `u`, then add the best `max_profit` values of its children

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxProfit(self, n: int, present: List[int], future: List[int], hierarchy: List[List[int]], budget: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxProfit(int n, vector<int>& present, vector<int>& future, vector<vector<int>>& hierarchy, int budget) {
        
    }
};
```
