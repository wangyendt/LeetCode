---
id: "3186"
slug: "maximum-total-damage-with-spell-casting"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","two-pointers","binary-search","dynamic-programming","counting","sorting"]
ac_rate: 42.73027623211447
likes: 109
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-total-damage-with-spell-casting/"
leetcode_com_url: "https://leetcode.com/problems/maximum-total-damage-with-spell-casting/"
---

# 3186. 施咒的最大总伤害 / Maximum Total Damage With Spell Casting

## 中文题目

一个魔法师有许多不同的咒语。

给你一个数组 `power` ，其中每个元素表示一个咒语的伤害值，可能会有多个咒语有相同的伤害值。

已知魔法师使用伤害值为 `power[i]` 的咒语时，他们就 **不能** 使用伤害为 `power[i] - 2` ，`power[i] - 1` ，`power[i] + 1` 或者 `power[i] + 2` 的咒语。

每个咒语最多只能被使用 **一次** 。

请你返回这个魔法师可以达到的伤害值之和的 **最大值** 。

**示例 1：**

**输入：**power = \[1,1,3,4\]

**输出：**6

**解释：**

可以使用咒语 0，1，3，伤害值分别为 1，1，4，总伤害值为 6 。

**示例 2：**

**输入：**power = \[7,1,6,6\]

**输出：**13

**解释：**

可以使用咒语 1，2，3，伤害值分别为 1，6，6，总伤害值为 13 。

**提示：**

- `1 <= power.length <= 105`
- `1 <= power[i] <= 109`

## English Statement

A magician has various spells.

You are given an array `power`, where each element represents the damage of a spell. Multiple spells can have the same damage value.

It is a known fact that if a magician decides to cast a spell with a damage of `power[i]`, they **cannot** cast any spell with a damage of `power[i] - 2`, `power[i] - 1`, `power[i] + 1`, or `power[i] + 2`.

Each spell can be cast **only once**.

Return the **maximum** possible *total damage* that a magician can cast.

**Example 1:**

**Input:** power = \[1,1,3,4\]

**Output:** 6

**Explanation:**

The maximum possible damage of 6 is produced by casting spells 0, 1, 3 with damage 1, 1, 4.

**Example 2:**

**Input:** power = \[7,1,6,6\]

**Output:** 13

**Explanation:**

The maximum possible damage of 13 is produced by casting spells 1, 2, 3 with damage 1, 6, 6.

**Constraints:**

- `1 <= power.length <= 105`
- `1 <= power[i] <= 109`

## Hints

- If we ever decide to use some spell with power `x`, then we will use all spells with power `x`.
- Think of dynamic programming.
- `dp[i][j]` represents the maximum damage considering up to the `i`-th unique spell and `j` represents the number of spells skipped (up to 3 as per constraints).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumTotalDamage(self, power: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumTotalDamage(vector<int>& power) {
        
    }
};
```
