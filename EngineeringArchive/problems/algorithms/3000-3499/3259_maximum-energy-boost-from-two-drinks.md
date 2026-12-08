---
id: "3259"
slug: "maximum-energy-boost-from-two-drinks"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 64.30864940798716
likes: 55
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-energy-boost-from-two-drinks/"
leetcode_com_url: "https://leetcode.com/problems/maximum-energy-boost-from-two-drinks/"
---

# 3259. 超级饮料的最大强化能量 / Maximum Energy Boost From Two Drinks

## 中文题目

来自未来的体育科学家给你两个整数数组 `energyDrinkA` 和 `energyDrinkB`，数组长度都等于 `n`。这两个数组分别代表 A、B 两种不同能量饮料每小时所能提供的强化能量。

你需要每小时饮用一种能量饮料来 **最大化** 你的总强化能量。然而，如果从一种能量饮料切换到另一种，你需要等待一小时来梳理身体的能量体系（在那个小时里你将不会获得任何强化能量）。

返回在接下来的 `n` 小时内你能获得的 **最大** 总强化能量。

**注意** 你可以选择从饮用任意一种能量饮料开始。

**示例 1：**

**输入：**energyDrinkA = \[1,3,1\], energyDrinkB = \[3,1,1\]

**输出：**5

**解释：**

要想获得 5 点强化能量，需要选择只饮用能量饮料 A（或者只饮用 B）。

**示例 2：**

**输入：**energyDrinkA = \[4,1,1\], energyDrinkB = \[1,1,3\]

**输出：**7

**解释：**

- 第一个小时饮用能量饮料 A。
- 切换到能量饮料 B ，在第二个小时无法获得强化能量。
- 第三个小时饮用能量饮料 B ，并获得强化能量。

**提示：**

- `n == energyDrinkA.length == energyDrinkB.length`
- `3 <= n <= 105`
- `1 <= energyDrinkA[i], energyDrinkB[i] <= 105`

## English Statement

You are given two integer arrays `energyDrinkA` and `energyDrinkB` of the same length `n` by a futuristic sports scientist. These arrays represent the energy boosts per hour provided by two different energy drinks, A and B, respectively.

You want to *maximize* your total energy boost by drinking one energy drink *per hour*. However, if you want to switch from consuming one energy drink to the other, you need to wait for *one hour* to cleanse your system (meaning you won't get any energy boost in that hour).

Return the **maximum** total energy boost you can gain in the next `n` hours.

**Note** that you can start consuming *either* of the two energy drinks.

**Example 1:**

**Input:** energyDrinkA = \[1,3,1\], energyDrinkB = \[3,1,1\]

**Output:** 5

**Explanation:**

To gain an energy boost of 5, drink only the energy drink A (or only B).

**Example 2:**

**Input:** energyDrinkA = \[4,1,1\], energyDrinkB = \[1,1,3\]

**Output:** 7

**Explanation:**

To gain an energy boost of 7:

- Drink the energy drink A for the first hour.
- Switch to the energy drink B and we lose the energy boost of the second hour.
- Gain the energy boost of the drink B in the third hour.

**Constraints:**

- `n == energyDrinkA.length == energyDrinkB.length`
- `3 <= n <= 105`
- `1 <= energyDrinkA[i], energyDrinkB[i] <= 105`

## Hints

- Can we solve it using dynamic programming?
- Define `dpA[i]` as the maximum energy boost if we consider only the first `i + 1` hours such that in the last hour, we drink the energy drink A.
- Similarly define `dpB[i]`.
- `dpA[i] = max(dpA[i - 1], dpB[i - 2]) + energyDrinkA[i]`
- Similarly, fill `dpB`.
- The answer is `max(dpA[n - 1], dpB[n - 1])`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxEnergyBoost(self, energyDrinkA: List[int], energyDrinkB: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxEnergyBoost(vector<int>& energyDrinkA, vector<int>& energyDrinkB) {
        
    }
};
```
