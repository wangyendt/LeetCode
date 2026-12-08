---
id: "3928"
slug: "minimum-cost-to-buy-apples-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["graph","array","shortest-path","heap-priority-queue"]
ac_rate: 48.415393322014715
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-cost-to-buy-apples-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-cost-to-buy-apples-ii/"
---

# 3928. 购买苹果的最低成本 II / Minimum Cost to Buy Apples II

## 中文题目

给你一个整数 `n` 和一个长度为 `n` 的整数数组 `prices`，其中 `prices[i]` 表示商店 `i` 中苹果的价格。

另给定一个二维整数数组 `roads`，其中 `roads[i] = [ui, vi, costi, taxi]` 表示一条 **双向** 道路：

- `ui` 和 `vi` 是该道路连接的两个商店。
- `costi` 表示在 **不携带苹果** 时通过该道路的花费。
- `taxi` 表示在 **携带苹果** 时，该道路费用相对于 `costi` 的乘数。

对于每个商店 `i`，你可以选择其中之一：

- 直接在商店 `i` 购买苹果，花费为 `prices[i]`。
- 以 **空手** 状态，通过 **任意数量** 的道路前往任意一家商店 `j`，以 `prices[j]` 的价格购买苹果，然后携带苹果返回商店 `i`。返回途中，每条道路的费用为 `cost * tax`。

前往商店时（空手）和返回时（携带苹果）所经过的路径可以 **不同**。

返回一个长度为 `n` 的整数数组 `ans`，其中 `ans[i]` 表示从商店 `i` 出发购买到苹果所需的 **最小** 总花费。

**示例 1：**

**输入：** n = 2, prices = \[8,3\], roads = \[\[0,1,1,2\]\]

**输出：** \[6,3\]

**解释：**

![](https://assets.leetcode.com/uploads/2025/08/22/screenshot-2025-08-23-at-23341-am.png)

| 商店 `i` | `prices[i]` | 商店 `j` | `prices[j]` | `costi` | `taxi` | 去程花费 | 返程花费 | 总花费 | 最小值 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 8 | 1 | 3 | 1 | 2 | 1 | `1 * 2 = 2` | `1 + 2 + 3 = 6` | `min(8, 6) = 6` |
| 1 | 3 | 0 | 8 | 1 | 2 | 1 | `1 * 2 = 2` | `1 + 2 + 8 = 11` | `min(3, 11) = 3` |

因此，答案为 `[6, 3]`。

**示例 2：**

**输入：** n = 3, prices = \[9,4,6\], roads = \[\[0,1,1,3\],\[1,2,4,2\]\]

**输出：** \[8,4,6\]

**解释：**

![](https://assets.leetcode.com/uploads/2025/08/22/screenshot-2025-08-23-at-23736-am.png)

| 商店 `i` | `prices[i]` | 商店 `j` | `prices[j]` | `costi` | `taxi` | 去程花费 | 返程花费 | 总花费 | 最小值 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 9 | 1 | 4 | 1 | 3 | 1 | `1 * 3 = 3` | `1 + 3 + 4 = 8` | `min(9, 8) = 8` |
| 1 | 4 | 2 | 6 | 4 | 2 | 4 | `4 * 2 = 8` | `4 + 8 + 6 = 18` | `min(4, 18) = 4` |
| 2 | 6 | 1 | 4 | 4 | 2 | 4 | `4 * 2 = 8` | `4 + 8 + 4 = 16` | `min(6, 16) = 6` |

因此，答案为 `[8, 4, 6]`。

**示例 3：**

**输入：** n = 3, prices = \[10,11,1\], roads = \[\[0,2,1,3\],\[1,2,3,4\],\[0,1,5,2\]\]

**输出：** \[5,11,1\]

**解释：**

![](https://assets.leetcode.com/uploads/2025/08/22/screenshot-2025-08-23-at-24644-am.png)

| 商店 `i` | `prices[i]` | 商店 `j` | `prices[j]` | `costi` | `taxi` | 去程花费 | 返程花费 | 总花费 | 最小值 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 10 | 2 | 1 | 1 | 3 | 1 | `1 * 3 = 3` | `1 + 3 + 1 = 5` | `min(10, 5) = 5` |
| 1 | 11 | 2 | 1 | 3 | 4 | 3 | `3 * 4 = 12` | `3 + 12 + 1 = 16` | `min(11, 16) = 11` |
| 2 | 1 | 0 | 10 | 1 | 3 | 1 | `1 * 3 = 3` | `1 + 3 + 10 = 14` | `min(1, 14) = 1` |

因此，答案为 `[5, 11, 1]`。

**提示：**

- `1 <= n <= 1000`
- `prices.length == n`
- `1 <= prices[i] <= 109`
- `0 <= roads.length <= min(n × (n - 1) / 2, 2000)`
- `roads[i] = [ui, vi, costi, taxi]`
- `0 <= ui, vi <= n - 1`
- `ui != vi`
- `1 <= costi <= 109`
- `1 <= taxi <= 100`
- 不存在重复边。

## English Statement

You are given an integer `n` and an integer array `prices` of length `n`, where `prices[i]` is the price of apples at shop `i`.

You are also given a 2D integer array `roads`, where `roads[i] = [ui, vi, costi, taxi]` represents a **bidirectional** road:

- `ui` and `vi` are the shops connected by the road.
- `costi` is the cost to travel the road **without** carrying apples.
- `taxi` is the multiplier applied to `costi` when traveling **with** apples.

For each shop `i`, you can either:

- Buy apples locally at shop `i` for `prices[i]`.
- Travel **empty** to any shop `j` using **any** number of roads, buy apples for `prices[j]`, and return to shop `i` while carrying apples, paying `cost * tax` on each road used for the return trip.

The forward path, where you travel empty, and the return path may be **different**.

Return an integer array `ans` of length `n`, where `ans[i]` is the **minimum** total cost to buy apples starting from shop `i`.

**Example 1:**

**Input:** n = 2, prices = \[8,3\], roads = \[\[0,1,1,2\]\]

**Output:** \[6,3\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/08/22/screenshot-2025-08-23-at-23341-am.png)

| Shop `i` | `prices[i]` | Shop `j` | `prices[j]` | `costi` | `taxi` | Travel cost | Return cost | Total | Minimum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 8 | 1 | 3 | 1 | 2 | 1 | `1 * 2 = 2` | `1 + 2 + 3 = 6` | `min(8, 6) = 6` |
| 1 | 3 | 0 | 8 | 1 | 2 | 1 | `1 * 2 = 2` | `1 + 2 + 8 = 11` | `min(3, 11) = 3` |

Thus, the answer is `[6, 3]`.

**Example 2:**

**Input:** n = 3, prices = \[9,4,6\], roads = \[\[0,1,1,3\],\[1,2,4,2\]\]

**Output:** \[8,4,6\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/08/22/screenshot-2025-08-23-at-23736-am.png)**​​​​​​​**

| Shop `i` | `prices[i]` | Shop `j` | `prices[j]` | `costi` | `taxi` | Travel cost | Return cost | Total | Minimum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 9 | 1 | 4 | 1 | 3 | 1 | `1 * 3 = 3` | `1 + 3 + 4 = 8` | `min(9, 8) = 8` |
| 1 | 4 | 2 | 6 | 4 | 2 | 4 | `4 * 2 = 8` | `4 + 8 + 6 = 18` | `min(4, 18) = 4` |
| 2 | 6 | 1 | 4 | 4 | 2 | 4 | `4 * 2 = 8` | `4 + 8 + 4 = 16` | `min(6, 16) = 6` |

Thus, the answer is `[8, 4, 6]`.

**Example 3:**

**Input:** n = 3, prices = \[10,11,1\], roads = \[\[0,2,1,3\],\[1,2,3,4\],\[0,1,5,2\]\]

**Output:** \[5,11,1\]

**Explanation:**

**​​​​​​​​​​​​​​**![](https://assets.leetcode.com/uploads/2025/08/22/screenshot-2025-08-23-at-24644-am.png)

| Shop `i` | `prices[i]` | Shop `j` | `prices[j]` | `costi` | `taxi` | Travel cost | Return cost | Total | Minimum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 10 | 2 | 1 | 1 | 3 | 1 | `1 * 3 = 3` | `1 + 3 + 1 = 5` | `min(10, 5) = 5` |
| 1 | 11 | 2 | 1 | 3 | 4 | 3 | `3 * 4 = 12` | `3 + 12 + 1 = 16` | `min(11, 16) = 11` |
| 2 | 1 | 0 | 10 | 1 | 3 | 1 | `1 * 3 = 3` | `1 + 3 + 10 = 14` | `min(1, 14) = 1` |

Thus, the answer is `[5, 11, 1]`.

**Constraints:**

- `1 <= n <= 1000`
- `prices.length == n`
- `1 <= prices[i] <= 109`
- `0 <= roads.length <= min(n × (n - 1) / 2, 2000)`
- `roads[i] = [ui, vi, costi, taxi]`
- `0 <= ui, vi <= n - 1`
- `ui != vi`
- `1 <= costi <= 109`
- `​​​​​​​1 <= tax​​​​​​​i <= 100`​​​​​​​
- There are no **repeated** edges.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCost(self, n: int, prices: List[int], roads: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> minCost(int n, vector<int>& prices, vector<vector<int>>& roads) {
        
    }
};
```
