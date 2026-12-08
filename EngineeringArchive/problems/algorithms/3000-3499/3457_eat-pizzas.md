---
id: "3457"
slug: "eat-pizzas"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 42.122944960686205
likes: 25
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/eat-pizzas/"
leetcode_com_url: "https://leetcode.com/problems/eat-pizzas/"
---

# 3457. 吃披萨 / Eat Pizzas!

## 中文题目

给你一个长度为 `n` 的整数数组 `pizzas`，其中 `pizzas[i]` 表示第 `i` 个披萨的重量。每天你会吃 **恰好** 4 个披萨。由于你的新陈代谢能力惊人，当你吃重量为 `W`、`X`、`Y` 和 `Z` 的披萨（其中 `W <= X <= Y <= Z`）时，你只会增加 1 个披萨的重量！体重增加规则如下：

- 在 **奇数天**（按 **1 开始计数**）你会增加 `Z` 的重量。
- 在 **偶数天**，你会增加 `Y` 的重量。

请你设计吃掉 **所有** 披萨的最优方案，并计算你可以增加的 **最大** 总重量。

**注意：**保证 `n` 是 4 的倍数，并且每个披萨只吃一次。

**示例 1：**

**输入：** pizzas = \[1,2,3,4,5,6,7,8\]

**输出：** 14

**解释：**

- 第 1 天，你吃掉下标为 `[1, 2, 4, 7] = [2, 3, 5, 8]` 的披萨。你增加的重量为 8。
- 第 2 天，你吃掉下标为 `[0, 3, 5, 6] = [1, 4, 6, 7]` 的披萨。你增加的重量为 6。

吃掉所有披萨后，你增加的总重量为 `8 + 6 = 14`。

**示例 2：**

**输入：** pizzas = \[2,1,1,1,1,1,1,1\]

**输出：** 3

**解释：**

- 第 1 天，你吃掉下标为 `[4, 5, 6, 0] = [1, 1, 1, 2]` 的披萨。你增加的重量为 2。
- 第 2 天，你吃掉下标为 `[1, 2, 3, 7] = [1, 1, 1, 1]` 的披萨。你增加的重量为 1。

吃掉所有披萨后，你增加的总重量为 `2 + 1 = 3`。

**提示：**

- `4 <= n == pizzas.length <= 2 * 105`
- `1 <= pizzas[i] <= 105`
- `n` 是 4 的倍数。

## English Statement

You are given an integer array `pizzas` of size `n`, where `pizzas[i]` represents the weight of the `ith` pizza. Every day, you eat **exactly** 4 pizzas. Due to your incredible metabolism, when you eat pizzas of weights `W`, `X`, `Y`, and `Z`, where `W <= X <= Y <= Z`, you gain the weight of only 1 pizza!

- On **odd-numbered** days **(1-indexed)**, you gain a weight of `Z`.
- On **even-numbered** days, you gain a weight of `Y`.

Find the **maximum** total weight you can gain by eating **all** pizzas optimally.

**Note**: It is guaranteed that `n` is a multiple of 4, and each pizza can be eaten only once.

**Example 1:**

**Input:** pizzas = \[1,2,3,4,5,6,7,8\]

**Output:** 14

**Explanation:**

- On day 1, you eat pizzas at indices `[1, 2, 4, 7] = [2, 3, 5, 8]`. You gain a weight of 8.
- On day 2, you eat pizzas at indices `[0, 3, 5, 6] = [1, 4, 6, 7]`. You gain a weight of 6.

The total weight gained after eating all the pizzas is `8 + 6 = 14`.

**Example 2:**

**Input:** pizzas = \[2,1,1,1,1,1,1,1\]

**Output:** 3

**Explanation:**

- On day 1, you eat pizzas at indices `[4, 5, 6, 0] = [1, 1, 1, 2]`. You gain a weight of 2.
- On day 2, you eat pizzas at indices `[1, 2, 3, 7] = [1, 1, 1, 1]`. You gain a weight of 1.

The total weight gained after eating all the pizzas is `2 + 1 = 3.`

**Constraints:**

- `4 <= n == pizzas.length <= 2 * 105`
- `1 <= pizzas[i] <= 105`
- `n` is a multiple of 4.

## Hints

- On odd-numbered days, it is optimal to pair the smallest three and the largest one.
- On even-numbered days, it is optimal to pair the smallest two and the largest two.
- There will be ceil((n / 4) / 2) odd-numbered days. Select pizzas for all odd-numbered days first.
- Select the remaining pizzas for the even-numbered days.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxWeight(self, pizzas: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxWeight(vector<int>& pizzas) {
        
    }
};
```
