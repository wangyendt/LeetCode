---
id: "3181"
slug: "maximum-total-reward-using-operations-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming","sorting"]
ac_rate: 43.09850089838827
likes: 45
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-total-reward-using-operations-ii/"
leetcode_com_url: "https://leetcode.com/problems/maximum-total-reward-using-operations-ii/"
---

# 3181. 执行操作可获得的最大总奖励 II / Maximum Total Reward Using Operations II

## 中文题目

给你一个整数数组 `rewardValues`，长度为 `n`，代表奖励的值。

最初，你的总奖励 `x` 为 0，所有下标都是 **未标记** 的。你可以执行以下操作 **任意次** ：

- 从区间 `[0, n - 1]` 中选择一个 **未标记** 的下标 `i`。
- 如果 `rewardValues[i]` **大于** 你当前的总奖励 `x`，则将 `rewardValues[i]` 加到 `x` 上（即 `x = x + rewardValues[i]`），并 **标记** 下标 `i`。

以整数形式返回执行最优操作能够获得的 **最大** 总奖励。

**示例 1：**

**输入：**rewardValues = \[1,1,3,3\]

**输出：**4

**解释：**

依次标记下标 0 和 2，总奖励为 4，这是可获得的最大值。

**示例 2：**

**输入：**rewardValues = \[1,6,4,3,2\]

**输出：**11

**解释：**

依次标记下标 0、2 和 1。总奖励为 11，这是可获得的最大值。

**提示：**

- `1 <= rewardValues.length <= 5 * 104`
- `1 <= rewardValues[i] <= 5 * 104`

## English Statement

You are given an integer array `rewardValues` of length `n`, representing the values of rewards.

Initially, your total reward `x` is 0, and all indices are **unmarked**. You are allowed to perform the following operation **any** number of times:

- Choose an **unmarked** index `i` from the range `[0, n - 1]`.
- If `rewardValues[i]` is **greater** than your current total reward `x`, then add `rewardValues[i]` to `x` (i.e., `x = x + rewardValues[i]`), and **mark** the index `i`.

Return an integer denoting the **maximum** *total reward* you can collect by performing the operations optimally.

**Example 1:**

**Input:** rewardValues = \[1,1,3,3\]

**Output:** 4

**Explanation:**

During the operations, we can choose to mark the indices 0 and 2 in order, and the total reward will be 4, which is the maximum.

**Example 2:**

**Input:** rewardValues = \[1,6,4,3,2\]

**Output:** 11

**Explanation:**

Mark the indices 0, 2, and 1 in order. The total reward will then be 11, which is the maximum.

**Constraints:**

- `1 <= rewardValues.length <= 5 * 104`
- `1 <= rewardValues[i] <= 5 * 104`

## Hints

- Sort the rewards array first.
- If we decide to apply some rewards, it's always optimal to apply them in order.
- The transition is given by: `dp[i][j] = dp[i - 1][j − rewardValues[i]]` if `j − rewardValues[i] < rewardValues[i]`.
- Note that the dp array is a boolean array. We just need 1 bit per element, so we can use a bitset or something similar. We just need a "stream" of bits and apply bitwise operations to optimize the computations by a constant factor.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxTotalReward(self, rewardValues: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxTotalReward(vector<int>& rewardValues) {
        
    }
};
```
