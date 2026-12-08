---
id: "4014"
slug: "minimum-total-price-after-applying-discounts"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 82.87112561174551
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-total-price-after-applying-discounts/"
leetcode_com_url: "https://leetcode.com/problems/minimum-total-price-after-applying-discounts/"
---

# 4014. 应用折扣后的最低总价 / Minimum Total Price After Applying Discounts

## 中文题目

给你两个整数数组 `prices` 和 `discounts`。

`prices[i]` 表示第 `ith` 件商品的价格，`discounts[j]` 表示一个折扣百分比。

你可以按照以下规则使用折扣：

- 每个折扣 **最多** 只能用于一件商品。
- 每件商品 **最多** 只能使用一个折扣。
- 商品也可以不使用任何折扣。

如果将 `d`% 的折扣应用于价格为 `p` 的商品，则其最终价格为 `(p * (100 - d)) / 100`。最终价格 **不进行四舍五入** 。

请以最优方式分配折扣，并返回所有商品最终价格之和的 **最小值** 。与实际答案的误差在 `10-5` 以内的结果都将被接受。

**示例 1：**

**输入：** prices = \[10,30,21\], discounts = \[50,60\]

**输出：** 32.50000

**解释：**

- 将 `discounts[1] = 60` 应用于 `prices[1] = 30`，则最终价格为 `30 * (100 - 60) / 100 = 12`。
- 将 `discounts[0] = 50` 应用于 `prices[2] = 21`，则最终价格为 `21 * (100 - 50) / 100 = 10.5`。
- `prices[0] = 10` 不使用折扣，因此价格仍为 10。

总价为 `12 + 10.5 + 10 = 32.50000`，这是可能得到的最小值。

**示例 2：**

**输入：** prices = \[100,70\], discounts = \[10,40,50\]

**输出：** 92.00000

**解释：**

- 将 `discounts[2] = 50` 应用于 `prices[0] = 100`，则最终价格为 `100 * (100 - 50) / 100 = 50`。
- 将 `discounts[1] = 40` 应用于 `prices[1] = 70`，则最终价格为 `70 * (100 - 40) / 100 = 42`。

总价为 `50 + 42 = 92.00000`，这是可能得到的最小值。

**示例 3：**

**输入：** prices = \[7,3,9\], discounts = \[100,100\]

**输出：** 3.00000

**解释：**

- 将 `discounts[0] = 100` 应用于 `prices[2] = 9`，则最终价格为 `9 * (100 - 100) / 100 = 0`。
- 将 `discounts[1] = 100` 应用于 `prices[0] = 7`，则最终价格为 `7 * (100 - 100) / 100 = 0`。
- `prices[1] = 3` 不使用折扣，因此价格仍为 3。

总价为 `0 + 0 + 3 = 3.00000`，这是可能得到的最小值。

**提示：**

- `1 <= prices.length, discounts.length <= 105`
- `1 <= prices[i] <= 105`
- `1 <= discounts[j] <= 100`

## English Statement

You are given two integer arrays `prices` and `discounts`.

The value `prices[i]` represents the price of the `ith` item, and `discounts[j]` represents a discount percentage.

You may apply discounts subject to the following rules:

- Each discount can be applied to **at most** one item.
- Each item can receive **at most** one discount.
- An item may also receive no discount.

If a discount of `d` percent is applied to an item with price `p`, its final price becomes `(p * (100 - d)) / 100`. The final price is **not** rounded.

Return the **minimum** possible sum of final prices after assigning discounts optimally. Answers within `10-5` of the actual answer will be accepted.

**Example 1:**

**Input:** prices = \[10,30,21\], discounts = \[50,60\]

**Output:** 32.50000

**Explanation:**

- Apply `discounts[1] = 60` to `prices[1] = 30`, thus `30 * (100 - 60) / 100 = 12`.
- Apply `discounts[0] = 50` to `prices[2] = 21`, thus `21 * (100 - 50) / 100 = 10.5`.
- `prices[0] = 10` receives no discount, so it stays 10.

The total is `12 + 10.5 + 10 = 32.50000`, which is the minimum possible.

**Example 2:**

**Input:** prices = \[100,70\], discounts = \[10,40,50\]

**Output:** 92.00000

**Explanation:**​​​​​​​

- Apply `discounts[2] = 50` to `prices[0] = 100`, thus `100 * (100 - 50) / 100 = 50`.
- Apply `discounts[1] = 40` to `prices[1] = 70`, thus `70 * (100 - 40) / 100 = 42`.

The total is `50 + 42 = 92.00000`, which is the minimum possible.

**Example 3:**

**Input:** prices = \[7,3,9\], discounts = \[100,100\]

**Output:** 3.00000

**Explanation:**

- Apply `discounts[0] = 100` to `prices[2] = 9`, thus `9 * (100 - 100) / 100 = 0`.
- Apply `discounts[1] = 100` to `prices[0] = 7`, thus `7 * (100 - 100) / 100 = 0`.
- `prices[1] = 3` receives no discount, so it stays 3.

The total is `0 + 0 + 3 = 3.00000`, which is the minimum possible.

**Constraints:**

- `1 <= prices.length, discounts.length <= 105`
- `1 <= prices[i] <= 105`
- `1 <= discounts[j] <= 100`

## Hints

- For an item with price `p` and a discount `d`, the amount saved is `p * d / 100`.
- To minimize the total final price, maximize the total amount saved. Consider sorting both arrays and pairing larger prices with larger discounts.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minPrice(self, prices: list[int], discounts: list[int]) -> float:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    double minPrice(vector<int>& prices, vector<int>& discounts) {
        
    }
};
```
