---
id: "2944"
slug: "minimum-number-of-coins-for-fruits"
difficulty: "Medium"
category: "Algorithms"
tags: ["queue","array","dynamic-programming","monotonic-queue","heap-priority-queue"]
ac_rate: 70.77768547511023
likes: 80
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-coins-for-fruits/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-coins-for-fruits/"
---

# 2944. 购买水果需要的最少金币数 / Minimum Number of Coins for Fruits

## 中文题目

给你一个 **下标从 0 开始的** 整数数组 `prices` ，其中 `prices[i]` 表示你购买第 `i + 1` 个水果需要花费的金币数目。

水果超市有如下促销活动：

- 如果你花费 `prices[i]` 购买了下标为 `i + 1` 的水果，那么你可以免费获得下标范围在 `[i + 1, i + i]` 的水果。

**注意** ，即使你 **可以** 免费获得水果 `j` ，你仍然可以花费 `prices[j - 1]` 个金币去购买它以获得它的奖励。

请你返回获得所有水果所需要的 **最少** 金币数。

**示例 1：**

**输入：**prices = \[3,1,2\]

**输出：**4

**解释：**

- 用 `prices[0] = 3` 个金币购买第 1 个水果，你可以免费获得第 2 个水果。
- 用 `prices[1] = 1` 个金币购买第 2 个水果，你可以免费获得第 3 个水果。
- 免费获得第 3 个水果。

请注意，即使您可以免费获得第 2 个水果作为购买第 1 个水果的奖励，但您购买它是为了获得其奖励，这是更优化的。

**示例 2：**

**输入：**prices = \[1,10,1,1\]

**输出：**2

**解释：**

- 用 `prices[0] = 1` 个金币购买第 1 个水果，你可以免费获得第 2 个水果。
- 免费获得第 2 个水果。
- 用 `prices[2] = 1` 个金币购买第 3 个水果，你可以免费获得第 4 个水果。
- 免费获得第 4 个水果。

**示例 3：**

**输入：**prices = \[26,18,6,12,49,7,45,45\]

**输出：**39

**解释：**

- 用 `prices[0] = 26` 个金币购买第 1 个水果，你可以免费获得第 2 个水果。
- 免费获得第 2 个水果。
- 用 `prices[2] = 6` 个金币购买第 3 个水果，你可以免费获得第 4，5，6（接下来的三个）水果。
- 免费获得第 4 个水果。
- 免费获得第 5 个水果。
- 用 `prices[5] = 7` 个金币购买第 6 个水果，你可以免费获得第 7 和 第 8 个水果。
- 免费获得第 7 个水果。
- 免费获得第 8 个水果。

请注意，即使您可以免费获得第 6 个水果作为购买第 3 个水果的奖励，但您购买它是为了获得其奖励，这是更优化的。

**提示：**

- `1 <= prices.length <= 1000`
- `1 <= prices[i] <= 105`

## English Statement

You are given an **0-indexed** integer array `prices` where `prices[i]` denotes the number of coins needed to purchase the `(i + 1)th` fruit.

The fruit market has the following reward for each fruit:

- If you purchase the `(i + 1)th` fruit at `prices[i]` coins, you can get any number of the next `i` fruits for free.

**Note** that even if you **can** take fruit `j` for free, you can still purchase it for `prices[j - 1]` coins to receive its reward.

Return the **minimum** number of coins needed to acquire all the fruits.

**Example 1:**

**Input:** prices = \[3,1,2\]

**Output:** 4

**Explanation:**

- Purchase the 1<sup>st</sup> fruit with `prices[0] = 3` coins, you are allowed to take the 2<sup>nd</sup> fruit for free.
- Purchase the 2<sup>nd</sup> fruit with `prices[1] = 1` coin, you are allowed to take the 3<sup>rd</sup> fruit for free.
- Take the 3<sup>rd</sup> fruit for free.

Note that even though you could take the 2<sup>nd</sup> fruit for free as a reward of buying 1<sup>st</sup> fruit, you purchase it to receive its reward, which is more optimal.

**Example 2:**

**Input:** prices = \[1,10,1,1\]

**Output:** 2

**Explanation:**

- Purchase the 1<sup>st</sup> fruit with `prices[0] = 1` coin, you are allowed to take the 2<sup>nd</sup> fruit for free.
- Take the 2<sup>nd</sup> fruit for free.
- Purchase the 3<sup>rd</sup> fruit for `prices[2] = 1` coin, you are allowed to take the 4<sup>th</sup> fruit for free.
- Take the 4<sup>t</sup><sup>h</sup> fruit for free.

**Example 3:**

**Input:** prices = \[26,18,6,12,49,7,45,45\]

**Output:** 39

**Explanation:**

- Purchase the 1<sup>st</sup> fruit with `prices[0] = 26` coin, you are allowed to take the 2<sup>nd</sup> fruit for free.
- Take the 2<sup>nd</sup> fruit for free.
- Purchase the 3<sup>rd</sup> fruit for `prices[2] = 6` coin, you are allowed to take the 4<sup>th</sup>, 5<sup>th</sup> and 6<sup>th</sup> (the next three) fruits for free.
- Take the 4<sup>t</sup><sup>h</sup> fruit for free.
- Take the 5<sup>t</sup><sup>h</sup> fruit for free.
- Purchase the 6<sup>th</sup> fruit with `prices[5] = 7` coin, you are allowed to take the 8<sup>th</sup> and 9<sup>th</sup> fruit for free.
- Take the 7<sup>t</sup><sup>h</sup> fruit for free.
- Take the 8<sup>t</sup><sup>h</sup> fruit for free.

Note that even though you could take the 6<sup>th</sup> fruit for free as a reward of buying 3<sup>rd</sup> fruit, you purchase it to receive its reward, which is more optimal.

**Constraints:**

- `1 <= prices.length <= 1000`
- `1 <= prices[i] <= 105`

## Hints

- The intended solution uses Dynamic Programming.
- Let `dp[i]` denote the minimum number of coins, such that we bought `ith` fruit and acquired all the fruits in the range `[i...n]`.
- ` dp[i] = min(dp[i], dp[j] + prices[i])  `, where `j` is in the range `[i + 1, i + 1 + i]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumCoins(self, prices: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumCoins(vector<int>& prices) {
        
    }
};
```
