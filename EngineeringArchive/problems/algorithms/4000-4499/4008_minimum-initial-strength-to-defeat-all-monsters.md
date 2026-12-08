---
id: "4008"
slug: "minimum-initial-strength-to-defeat-all-monsters"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","binary-search","prefix-sum"]
ac_rate: 51.48692225008957
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-initial-strength-to-defeat-all-monsters/"
leetcode_com_url: "https://leetcode.com/problems/minimum-initial-strength-to-defeat-all-monsters/"
---

# 4008. 击败所有怪物的最小初始强度 / Minimum Initial Strength to Defeat All Monsters

## 中文题目

给你一个整数数组 `monsters`，其中 `monsters[i]` 表示第 `i` 个怪物的强度。

同时给你一个二维整数数组 `boosts`，其中 `boosts[i] = [li, ri, vi]` 表示与下标在 `[li, ri]` 范围内的任意怪物战斗时，你的 **临时加成** 会增加 `vi`。加成范围可能会重叠，所有适用的加成值将被相加。

你以一个 **非负** 初始强度开始，并从左到右依次与怪物战斗。

对于下标为 `i` 的每个怪物：

- 令 `bonus` 为适用于怪物 `i` 的所有加成值之 **和**。
- 只有你的当前强度加上 `bonus` **至少** 为 `monsters[i]` 时，你才能击败该怪物。
- 击败怪物后，你的当前强度会减少 `monsters[i]`。如果强度变为 **负数**，则将其设置为 0。

返回击败所有怪物所需的 **最小** 初始强度。

注意：临时加成仅用于确定是否可以击败当前怪物。它不会以其他方式改变你的当前强度。

**示例 1：**

**输入：** monsters = \[5,10,15\], boosts = \[\[1,1,10\]\]

**输出：** 30

**解释：**

让我们以 30 的初始强度开始。

- `monsters[0] = 5`：在下标 0 处，加成为 0。由于 `30 + 0 >= 5`，该怪物可以被击败。强度变为 `30 - 5 = 25`。
- `monsters[1] = 10`：在下标 1 处，加成为 10。由于 `25 + 10 >= 10`，该怪物可以被击败。强度变为 `25 - 10 = 15`。
- `monsters[2] = 15`：在下标 2 处，加成为 0。由于 `15 + 0 >= 15`，该怪物可以被击败。强度变为 `15 - 15 = 0`。

因此，所需的最小初始强度是 30。

**示例 2：**

**输入：** monsters = \[5,10,15\], boosts = \[\[1,2,10\],\[1,2,5\]\]

**输出：** 5

**解释：**

让我们以 5 的初始强度开始。

- `monsters[0] = 5`：加成为 0。由于 `5 + 0 >= 5`，该怪物可以被击败。强度变为 `5 - 5 = 0`。
- `monsters[1] = 10`：两个重叠的加成提供 `bonus = 10 + 5 = 15`。由于 `0 + 15 >= 10`，该怪物可以被击败。强度保持为 0。
- `monsters[2] = 15`：两个重叠的加成再次提供 `bonus = 15`。由于 `0 + 15 >= 15`，该怪物可以被击败。强度保持为 0。

因此，所需的最小初始强度是 5。

**提示：**

- `1 <= monsters.length <= 5 * 104`
- `1 <= monsters[i] <= 109`
- `0 <= boosts.length <= 5 * 104`
- `boosts[i] == [li, ri, vi]`
- `0 <= li <= ri < monsters.length`
- `1 <= vi <= 109`

## English Statement

You are given an integer array `monsters`, where `monsters[i]` represents the strength of the `ith` monster.

You are also given a 2D integer array `boosts`, where `boosts[i] = [li, ri, vi]` indicates that `vi` is added to your **temporary bonus** while fighting any monster whose index lies in `[li, ri]`. Boost ranges may overlap, and the values of all applicable boosts are added together.

You start with a **non-negative** initial strength and fight the monsters from left to right.

For each monster at index `i`:

- Let `bonus` be the **sum** of the values of all boosts that apply to monster `i`.
- You can defeat the monster only if your current strength plus `bonus` is **at least** `monsters[i]`.
- After defeating the monster, only your current strength decreases by `monsters[i]`. If it becomes **negative**, it is set to 0.

Return the **minimum** initial strength required to defeat all monsters.

Note: The temporary bonus is used only to determine whether the current monster can be defeated. It does not otherwise change your current strength.

**Example 1:**

**Input:** monsters = \[5,10,15\], boosts = \[\[1,1,10\]\]

**Output:** 30

**Explanation:**

Let's start with an initial strength of 30.

- `monsters[0] = 5`: At index 0, the bonus is 0. Since `30 + 0 >= 5`, this monster can be defeated. The strength becomes `30 - 5 = 25`.
- `monsters[1] = 10`: At index 1, the bonus is 10. Since `25 + 10 >= 10`, this monster can be defeated. The strength becomes `25 - 10 = 15`.
- `monsters[2] = 15`: At index 2, the bonus is 0. Since `15 + 0 >= 15`, this monster can be defeated. The strength becomes `15 - 15 = 0`.

Thus, the minimum initial strength required is 30.

**Example 2:**

**Input:** monsters = \[5,10,15\], boosts = \[\[1,2,10\],\[1,2,5\]\]

**Output:** 5

**Explanation:**

Let's start with an initial strength of 5.

- `monsters[0] = 5`: The bonus is 0. Since `5 + 0 >= 5`, the monster can be defeated. The strength becomes `5 - 5 = 0`.
- `monsters[1] = 10`: The two overlapping boosts provide `bonus = 10 + 5 = 15`. Since `0 + 15 >= 10`, the monster can be defeated. The strength remains 0.
- `monsters[2] = 15`: The two overlapping boosts again provide `bonus = 15`. Since `0 + 15 >= 15`, the monster can be defeated. The strength remains 0.

Thus, the minimum initial strength required is 5.

**Constraints:**

- `1 <= monsters.length <= 5 * 104`
- `1 <= monsters[i] <= 109`
- `0 <= boosts.length <= 5 * 104`
- `boosts[i] == [li, ri, vi]`
- `0 <= li <= ri < monsters.length`
- `1 <= vi <= 109`​​​​​​​

## Hints

- Use a difference array to compute the total temporary bonus applied at every monster.
- Before fighting monster `i`, your current strength is `max(0, initialStrength - prefixSum)`, where `prefixSum` is the total strength of all previously defeated monsters.
- If `bonus[i] < monsters[i]`, then the initial strength must be at least `prefixSum + monsters[i] - bonus[i]`. Take the maximum of this value over all monsters.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minInitialStrength(self, monsters: list[int], boosts: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minInitialStrength(vector<int>& monsters, vector<vector<int>>& boosts) {
        
    }
};
```
