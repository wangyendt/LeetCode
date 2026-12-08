---
id: "3693"
slug: "climbing-stairs-ii"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 68.07855217558722
likes: 43
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/climbing-stairs-ii/"
leetcode_com_url: "https://leetcode.com/problems/climbing-stairs-ii/"
---

# 3693. 爬楼梯 II / Climbing Stairs II

## 中文题目

你正在爬一个有 `n + 1` 级台阶的楼梯，台阶编号从 `0` 到 `n`。

你还得到了一个长度为 `n` 的 **下标从 0 开始** 的整数数组 `costs`，其中 `costs[i]` 是编号为 `i + 1` 级台阶的成本。

从编号为 `i` 级台阶，你 **只能** 跳到编号为 `i + 1`、`i + 2` 或 `i + 3` 级台阶。从编号为 `i` 级台阶跳到编号为 `j` 级台阶的成本定义为： `costs[j - 1] + (j - i)2`

你从编号为 0 级台阶开始，初始 `cost = 0`。

返回到达编号为 `n` 级台阶所需的 **最小** 总成本。

****示例 1:****

**输入：**n = 4, costs = \[1,2,3,4\]

**输出：**13

**解释：**

一个最优路径是 `0 → 1 → 2 → 4`

| 跳跃 | 成本计算 | 成本 |
| --- | --- | --- |
| 0 → 1 | `costs[1] + (1 - 0)2 = 1 + 1` | 2 |
| 1 → 2 | `costs[2] + (2 - 1)2 = 2 + 1` | 3 |
| 2 → 4 | `costs[4] + (4 - 2)2 = 4 + 4` | 8 |

因此，最小总成本为 `2 + 3 + 8 = 13`

****示例 2:****

**输入：**n = 4, costs = \[5,1,6,2\]

**输出：**11

**解释：**

一个最优路径是 `0 → 2 → 4`

| 跳跃 | 成本计算 | 成本 |
| --- | --- | --- |
| 0 → 2 | `costs[2] + (2 - 0)2 = 1 + 4` | 5 |
| 2 → 4 | `costs[4] + (4 - 2)2 = 2 + 4` | 6 |

因此，最小总成本为 `5 + 6 = 11`

****示例 3:****

**输入：**n = 3, costs = \[9,8,3\]

**输出：**12

**解释：**

最优路径是 `0 → 3`，总成本 = `costs[3] + (3 - 0)2 = 3 + 9 = 12`

**提示:**

- `1 <= n == costs.length <= 105`
- `1 <= costs[i] <= 104`

## English Statement

You are climbing a staircase with `n + 1` steps, numbered from 0 to `n`.

You are also given a **1-indexed** integer array `costs` of length `n`, where `costs[i]` is the cost of step `i`.

From step `i`, you can jump **only** to step `i + 1`, `i + 2`, or `i + 3`. The cost of jumping from step `i` to step `j` is defined as: `costs[j] + (j - i)2`

You start from step 0 with `cost = 0`.

Return the **minimum** total cost to reach step `n`.

**Example 1:**

**Input:** n = 4, costs = \[1,2,3,4\]

**Output:** 13

**Explanation:**

One optimal path is `0 → 1 → 2 → 4`

| Jump | Cost Calculation | Cost |
| --- | --- | --- |
| 0 → 1 | `costs[1] + (1 - 0)2 = 1 + 1` | 2 |
| 1 → 2 | `costs[2] + (2 - 1)2 = 2 + 1` | 3 |
| 2 → 4 | `costs[4] + (4 - 2)2 = 4 + 4` | 8 |

Thus, the minimum total cost is `2 + 3 + 8 = 13`

**Example 2:**

**Input:** n = 4, costs = \[5,1,6,2\]

**Output:** 11

**Explanation:**

One optimal path is `0 → 2 → 4`

| Jump | Cost Calculation | Cost |
| --- | --- | --- |
| 0 → 2 | `costs[2] + (2 - 0)2 = 1 + 4` | 5 |
| 2 → 4 | `costs[4] + (4 - 2)2 = 2 + 4` | 6 |

Thus, the minimum total cost is `5 + 6 = 11`

**Example 3:**

**Input:** n = 3, costs = \[9,8,3\]

**Output:** 12

**Explanation:**

The optimal path is `0 → 3` with total cost = `costs[3] + (3 - 0)2 = 3 + 9 = 12`

**Constraints:**

- `1 <= n == costs.length <= 105​​​​​​​`
- `1 <= costs[i] <= 104`

## Hints

- Use dynamic programming where `dp[j]` represents the minimum cost to reach step `j`.
- From step `i`, you can jump to `i+1`, `i+2`, or `i+3`. Transition depends only on the previous three states.
- `dp[j] = min(dp[i] + costs[j] + (j - i)2)` for all `i` in {`j-1`, `j-2`, `j-3`}.
- Initialize `dp[0] = 0` and compute up to `dp[n]`; the answer is `dp[n]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int climbStairs(int n, vector<int>& costs) {
        
    }
};
```
