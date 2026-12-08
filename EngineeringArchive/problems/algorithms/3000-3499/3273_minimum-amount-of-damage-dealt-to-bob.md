---
id: "3273"
slug: "minimum-amount-of-damage-dealt-to-bob"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 50.29325513196481
likes: 12
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-amount-of-damage-dealt-to-bob/"
leetcode_com_url: "https://leetcode.com/problems/minimum-amount-of-damage-dealt-to-bob/"
---

# 3273. 对 Bob 造成的最少伤害 / Minimum Amount of Damage Dealt to Bob

## 中文题目

给你一个整数 `power` 和两个整数数组 `damage` 和 `health` ，两个数组的长度都为 `n` 。

Bob 有 `n` 个敌人，如果第 `i` 个敌人还活着（也就是健康值 `health[i] > 0` 的时候），每秒钟会对 Bob 造成 `damage[i]` **点** 伤害。

每一秒中，在敌人对 Bob 造成伤害 **之后** ，Bob 会选择 **一个** 还活着的敌人进行攻击，该敌人的健康值减少 `power` 。

请你返回 Bob 将 **所有** `n` 个敌人都消灭之前，**最少** 会受到多少伤害。

**示例 1：**

**输入：**power = 4, damage = \[1,2,3,4\], health = \[4,5,6,8\]

**输出：**39

**解释：**

- 最开始 2 秒内都攻击敌人 3 ，然后敌人 3 会被消灭，这段时间内对 Bob 的总伤害是 `10 + 10 = 20` 点。
- 接下来 2 秒内都攻击敌人 2 ，然后敌人 2 会被消灭，这段时间内对 Bob 的总伤害是 `6 + 6 = 12` 点。
- 接下来 1 秒内都攻击敌人 0 ，然后敌人 0 会被消灭，这段时间内对 Bob 的总伤害是 `3` 点。
- 接下来 2 秒内都攻击敌人 1 ，然后敌人 1 会被消灭，这段时间内对 Bob 的总伤害是 `2 + 2 = 4` 点。

**示例 2：**

**输入：**power = 1, damage = \[1,1,1,1\], health = \[1,2,3,4\]

**输出：**20

**解释：**

- 最开始 1 秒内都攻击敌人 0 ，然后敌人 0 会被消灭，这段时间对 Bob 的总伤害是 `4` 点。
- 接下来 2 秒内都攻击敌人 1 ，然后敌人 1 会被消灭，这段时间对 Bob 的总伤害是 `3 + 3 = 6` 点。
- 接下来 3 秒内都攻击敌人 2 ，然后敌人 2 会被消灭，这段时间对 Bob 的总伤害是 `2 + 2 + 2 = 6` 点。
- 接下来 4 秒内都攻击敌人 3 ，然后敌人 3 会被消灭，这段时间对 Bob 的总伤害是 `1 + 1 + 1 + 1 = 4` 点。

**示例 3：**

**输入：**power = 8, damage = \[40\], health = \[59\]

**输出：**320

**提示：**

- `1 <= power <= 104`
- `1 <= n == damage.length == health.length <= 105`
- `1 <= damage[i], health[i] <= 104`

## English Statement

You are given an integer `power` and two integer arrays `damage` and `health`, both having length `n`.

Bob has `n` enemies, where enemy `i` will deal Bob `damage[i]` **points** of damage per second while they are *alive* (i.e. `health[i] > 0`).

Every second, **after** the enemies deal damage to Bob, he chooses **one** of the enemies that is still *alive* and deals `power` points of damage to them.

Determine the **minimum** total amount of damage points that will be dealt to Bob before **all** `n` enemies are *dead*.

**Example 1:**

**Input:** power = 4, damage = \[1,2,3,4\], health = \[4,5,6,8\]

**Output:** 39

**Explanation:**

- Attack enemy 3 in the first two seconds, after which enemy 3 will go down, the number of damage points dealt to Bob is `10 + 10 = 20` points.
- Attack enemy 2 in the next two seconds, after which enemy 2 will go down, the number of damage points dealt to Bob is `6 + 6 = 12` points.
- Attack enemy 0 in the next second, after which enemy 0 will go down, the number of damage points dealt to Bob is `3` points.
- Attack enemy 1 in the next two seconds, after which enemy 1 will go down, the number of damage points dealt to Bob is `2 + 2 = 4` points.

**Example 2:**

**Input:** power = 1, damage = \[1,1,1,1\], health = \[1,2,3,4\]

**Output:** 20

**Explanation:**

- Attack enemy 0 in the first second, after which enemy 0 will go down, the number of damage points dealt to Bob is `4` points.
- Attack enemy 1 in the next two seconds, after which enemy 1 will go down, the number of damage points dealt to Bob is `3 + 3 = 6` points.
- Attack enemy 2 in the next three seconds, after which enemy 2 will go down, the number of damage points dealt to Bob is `2 + 2 + 2 = 6` points.
- Attack enemy 3 in the next four seconds, after which enemy 3 will go down, the number of damage points dealt to Bob is `1 + 1 + 1 + 1 = 4` points.

**Example 3:**

**Input:** power = 8, damage = \[40\], health = \[59\]

**Output:** 320

**Constraints:**

- `1 <= power <= 104`
- `1 <= n == damage.length == health.length <= 105`
- `1 <= damage[i], health[i] <= 104`

## Hints

- Can we use sorting here along with a custom comparator?
- For any two enemies `i` and `j` with damages `damage[i]` and `damage[j]`, and time to take each of them down `ti` and `tj`, when is it better to choose enemy `i` over enemy `j` first?

## Similar Questions

- [完成旅途的最少时间](https://leetcode.cn/problems/minimum-time-to-complete-trips/) (Medium)
- [商店的最少代价](https://leetcode.cn/problems/minimum-penalty-for-a-shop/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minDamage(self, power: int, damage: List[int], health: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minDamage(int power, vector<int>& damage, vector<int>& health) {
        
    }
};
```
