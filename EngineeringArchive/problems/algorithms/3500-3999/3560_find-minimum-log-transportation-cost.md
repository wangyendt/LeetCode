---
id: "3560"
slug: "find-minimum-log-transportation-cost"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 51.665211425720344
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-minimum-log-transportation-cost/"
leetcode_com_url: "https://leetcode.com/problems/find-minimum-log-transportation-cost/"
---

# 3560. 木材运输的最小成本 / Find Minimum Log Transportation Cost

## 中文题目

给你三个整数 `n`、`m` 和 `k`。

有两根长度分别为 `n` 和 `m` 单位的木材，需要通过三辆卡车运输。每辆卡车最多只能装载一根长度 **不超过** `k` 单位的木材。

你可以将木材切成更小的段，其中将长度为 `x` 的木材切割成长度为 `len1` 和 `len2` 的段的成本为 `cost = len1 * len2`，并且满足 `len1 + len2 = x`。

返回将木材分配到卡车上的 **最小总成本** 。如果木材不需要切割，总成本为 0。

**示例 1：**

**输入：** n = 6, m = 5, k = 5

**输出：** 5

**解释：**

将长度为 6 的木材切割成长度为 1 和 5 的两段，成本为 `1 * 5 == 5`。现在三段长度分别为 1、5 和 5 的木材可以分别装载到每辆卡车。

**示例 2：**

**输入：** n = 4, m = 4, k = 6

**输出：** 0

**解释：**

两根木材已经可以直接装载到卡车上，因此不需要切割。

**提示：**

- `2 <= k <= 105`
- `1 <= n, m <= 2 * k`
- 输入数据保证木材总存在能被运输的方案。

## English Statement

You are given integers `n`, `m`, and `k`.

There are two logs of lengths `n` and `m` units, which need to be transported in three trucks where each truck can carry one log with length **at most** `k` units.

You may cut the logs into smaller pieces, where the cost of cutting a log of length `x` into logs of length `len1` and `len2` is `cost = len1 * len2` such that `len1 + len2 = x`.

Return the **minimum total cost** to distribute the logs onto the trucks. If the logs don't need to be cut, the total cost is 0.

**Example 1:**

**Input:** n = 6, m = 5, k = 5

**Output:** 5

**Explanation:**

Cut the log with length 6 into logs with length 1 and 5, at a cost equal to `1 * 5 == 5`. Now the three logs of length 1, 5, and 5 can fit in one truck each.

**Example 2:**

**Input:** n = 4, m = 4, k = 6

**Output:** 0

**Explanation:**

The two logs can fit in the trucks already, hence we don't need to cut the logs.

**Constraints:**

- `2 <= k <= 105`
- `1 <= n, m <= 2 * k`
- The input is generated such that it is always possible to transport the logs.

## Hints

- If both logs have a length less than `k`, cost is zero.
- Can we transport the logs if both logs have length greater than `k`.
- Otherwise, pick the log with greater length and cut it into logs with lengths `len1` and `len2` such that `len1 + len2` equals the original length.
- To minimize the cost `len1 * len2`, choose `len1` and `len2` as far apart as possible (e.g. `1` and `length−1`).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minCuttingCost(self, n: int, m: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minCuttingCost(int n, int m, int k) {
        
    }
};
```
