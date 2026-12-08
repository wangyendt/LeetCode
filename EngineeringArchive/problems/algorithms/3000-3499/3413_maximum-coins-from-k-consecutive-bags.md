---
id: "3413"
slug: "maximum-coins-from-k-consecutive-bags"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","binary-search","prefix-sum","sorting","sliding-window"]
ac_rate: 28.83159886471145
likes: 20
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-coins-from-k-consecutive-bags/"
leetcode_com_url: "https://leetcode.com/problems/maximum-coins-from-k-consecutive-bags/"
---

# 3413. 收集连续 K 个袋子可以获得的最多硬币数量 / Maximum Coins From K Consecutive Bags

## 中文题目

在一条数轴上有无限多个袋子，每个坐标对应一个袋子。其中一些袋子里装有硬币。

给你一个二维数组 `coins`，其中 `coins[i] = [li, ri, ci]` 表示从坐标 `li` 到 `ri` 的每个袋子中都有 `ci` 枚硬币。

数组 `coins` 中的区间互不重叠。

另给你一个整数 `k`。

返回通过收集连续 `k` 个袋子可以获得的 **最多** 硬币数量。

**示例 1：**

**输入：** coins = \[\[8,10,1\],\[1,3,2\],\[5,6,4\]\], k = 4

**输出：** 10

**解释：**

选择坐标为 `[3, 4, 5, 6]` 的袋子可以获得最多硬币：`2 + 0 + 4 + 4 = 10`。

**示例 2：**

**输入：** coins = \[\[1,10,3\]\], k = 2

**输出：** 6

**解释：**

选择坐标为 `[1, 2]` 的袋子可以获得最多硬币：`3 + 3 = 6`。

**提示：**

- `1 <= coins.length <= 105`
- `1 <= k <= 109`
- `coins[i] == [li, ri, ci]`
- `1 <= li <= ri <= 109`
- `1 <= ci <= 1000`
- 给定的区间互不重叠。

## English Statement

There are an infinite amount of bags on a number line, one bag for each coordinate. Some of these bags contain coins.

You are given a 2D array `coins`, where `coins[i] = [li, ri, ci]` denotes that every bag from `li` to `ri` contains `ci` coins.

The segments that `coins` contain are non-overlapping.

You are also given an integer `k`.

Return the **maximum** amount of coins you can obtain by collecting `k` consecutive bags.

**Example 1:**

**Input:** coins = \[\[8,10,1\],\[1,3,2\],\[5,6,4\]\], k = 4

**Output:** 10

**Explanation:**

Selecting bags at positions `[3, 4, 5, 6]` gives the maximum number of coins: `2 + 0 + 4 + 4 = 10`.

**Example 2:**

**Input:** coins = \[\[1,10,3\]\], k = 2

**Output:** 6

**Explanation:**

Selecting bags at positions `[1, 2]` gives the maximum number of coins: `3 + 3 = 6`.

**Constraints:**

- `1 <= coins.length <= 105`
- `1 <= k <= 109`
- `coins[i] == [li, ri, ci]`
- `1 <= li <= ri <= 109`
- `1 <= ci <= 1000`
- The given segments are non-overlapping.

## Hints

- An optimal starting position for `k` consecutive bags will be either `li` or `ri - k + 1`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumCoins(vector<vector<int>>& coins, int k) {
        
    }
};
```
