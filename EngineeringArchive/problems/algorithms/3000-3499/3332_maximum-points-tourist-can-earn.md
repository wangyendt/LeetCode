---
id: "3332"
slug: "maximum-points-tourist-can-earn"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","matrix"]
ac_rate: 56.89292078405961
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-points-tourist-can-earn/"
leetcode_com_url: "https://leetcode.com/problems/maximum-points-tourist-can-earn/"
---

# 3332. 旅客可以得到的最多点数 / Maximum Points Tourist Can Earn

## 中文题目

给你两个整数 `n` 和 `k` ，和两个二维整数数组 `stayScore` 和 `travelScore` 。

一位旅客正在一个有 `n` 座城市的国家旅游，每座城市都 **直接** 与其他所有城市相连。这位游客会旅游 **恰好** `k` 天（下标从 **0** 开始），且旅客可以选择 **任意** 城市作为起点。

每一天，这位旅客都有两个选择：

- **留在当前城市：**如果旅客在第 `i` 天停留在前一天所在的城市 `curr` ，旅客会获得 `stayScore[i][curr]` 点数。
- **前往另外一座城市：**如果旅客从城市 `curr` 前往城市 `dest` ，旅客会获得 `travelScore[curr][dest]` 点数。

请你返回这位旅客可以获得的 **最多** 点数。

**示例 1：**

**输入：**n = 2, k = 1, stayScore = \[\[2,3\]\], travelScore = \[\[0,2\],\[1,0\]\]

**输出：**3

**解释：**

旅客从城市 1 出发并停留在城市 1 可以得到最多点数。

**示例 2：**

**输入：**n = 3, k = 2, stayScore = \[\[3,4,2\],\[2,1,2\]\], travelScore = \[\[0,2,1\],\[2,0,4\],\[3,2,0\]\]

**输出：**8

**解释：**

旅客从城市 1 出发，第 0 天停留在城市 1 ，第 1 天前往城市 2 ，可以得到最多点数。

**提示：**

- `1 <= n <= 200`
- `1 <= k <= 200`
- `n == travelScore.length == travelScore[i].length == stayScore[i].length`
- `k == stayScore.length`
- `1 <= stayScore[i][j] <= 100`
- `0 <= travelScore[i][j] <= 100`
- `travelScore[i][i] == 0`

## English Statement

You are given two integers, `n` and `k`, along with two 2D integer arrays, `stayScore` and `travelScore`.

A tourist is visiting a country with `n` cities, where each city is **directly** connected to every other city. The tourist's journey consists of **exactly** `k` **0-indexed** days, and they can choose **any** city as their starting point.

Each day, the tourist has two choices:

- **Stay in the current city**: If the tourist stays in their current city `curr` during day `i`, they will earn `stayScore[i][curr]` points.
- **Move to another city**: If the tourist moves from their current city `curr` to city `dest`, they will earn `travelScore[curr][dest]` points.

Return the **maximum** possible points the tourist can earn.

**Example 1:**

**Input:** n = 2, k = 1, stayScore = \[\[2,3\]\], travelScore = \[\[0,2\],\[1,0\]\]

**Output:** 3

**Explanation:**

The tourist earns the maximum number of points by starting in city 1 and staying in that city.

**Example 2:**

**Input:** n = 3, k = 2, stayScore = \[\[3,4,2\],\[2,1,2\]\], travelScore = \[\[0,2,1\],\[2,0,4\],\[3,2,0\]\]

**Output:** 8

**Explanation:**

The tourist earns the maximum number of points by starting in city 1, staying in that city on day 0, and traveling to city 2 on day 1.

**Constraints:**

- `1 <= n <= 200`
- `1 <= k <= 200`
- `n == travelScore.length == travelScore[i].length == stayScore[i].length`
- `k == stayScore.length`
- `1 <= stayScore[i][j] <= 100`
- `0 <= travelScore[i][j] <= 100`
- `travelScore[i][i] == 0`

## Hints

- Use DP.
- `dp[i][j]` is the maximum score that you can achieve in your last `i` actions by starting from city `j`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxScore(self, n: int, k: int, stayScore: List[List[int]], travelScore: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxScore(int n, int k, vector<vector<int>>& stayScore, vector<vector<int>>& travelScore) {
        
    }
};
```
