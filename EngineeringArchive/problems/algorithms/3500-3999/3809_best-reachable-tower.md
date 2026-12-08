---
id: "3809"
slug: "best-reachable-tower"
difficulty: "Medium"
category: "Algorithms"
tags: ["array"]
ac_rate: 59.32527052832591
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/best-reachable-tower/"
leetcode_com_url: "https://leetcode.com/problems/best-reachable-tower/"
---

# 3809. 最好可到达的塔 / Best Reachable Tower

## 中文题目

给你一个二维整数数组 `towers`，其中 `towers[i] = [xi, yi, qi]` 表示第 `i` 座塔的坐标 `(xi, yi)` 和质量因子 `qi`。

另外给你一个整数数组 `center = [cx, cy]` 表示你的位置，以及一个整数 `radius`。

如果一座塔与 `center` 之间的 **曼哈顿距离****小于或等于** `radius`，则称该塔是 **可到达的**。

在所有可到达的塔中：

- 返回质量因子 **最大** 的塔的坐标。
- 如果存在并列的塔，返回坐标 **字典序最小** 的塔。如果没有塔是可到达的，返回 `[-1, -1]`。

两点 `(xi, yi)` 和 `(xj, yj)` 之间的 **曼哈顿距离** 为 `|xi - xj| + |yi - yj|`。

坐标 `[xi, yi]` **字典序小于** `[xj, yj]` 是指：`xi < xj`，或者 `xi == xj` 且 `yi < yj`。

`|x|` 表示 `x` 的 **绝对值**。

**示例 1：**

**输入：** towers = \[\[1,2,5\], \[2,1,7\], \[3,1,9\]\], center = \[1,1\], radius = 2

**输出：** \[3,1\]

**解释：**

- 塔 `[1, 2, 5]`：曼哈顿距离 = `|1 - 1| + |2 - 1| = 1`，可到达。
- 塔 `[2, 1, 7]`：曼哈顿距离 = `|2 - 1| + |1 - 1| = 1`，可到达。
- 塔 `[3, 1, 9]`：曼哈顿距离 = `|3 - 1| + |1 - 1| = 2`，可到达。

所有塔都是可到达的。最大质量因子为 9，对应塔 `[3, 1]`。

**示例 2：**

**输入：** towers = \[\[1,3,4\], \[2,2,4\], \[4,4,7\]\], center = \[0,0\], radius = 5

**输出：** \[1,3\]

**解释：**

- 塔 `[1, 3, 4]`：曼哈顿距离 = `|1 - 0| + |3 - 0| = 4`，可到达。
- 塔 `[2, 2, 4]`：曼哈顿距离 = `|2 - 0| + |2 - 0| = 4`，可到达。
- 塔 `[4, 4, 7]`：曼哈顿距离 = `|4 - 0| + |4 - 0| = 8`，不可到达。

在可到达的塔中，最大质量因子为 4。`[1, 3]` 和 `[2, 2]` 的质量因子相同，因此返回字典序较小的坐标 `[1, 3]`。

**示例 3：**

**输入：** towers = \[\[5,6,8\], \[0,3,5\]\], center = \[1,2\], radius = 1

**输出：** \[-1,-1\]

**解释：**

- 塔 `[5, 6, 8]`：曼哈顿距离 = `|5 - 1| + |6 - 2| = 8`，不可到达。
- 塔 `[0, 3, 5]`：曼哈顿距离 = `|0 - 1| + |3 - 2| = 2`，不可到达。

在给定半径内没有可到达的塔，故返回 `[-1, -1]`。

**提示：**

- `1 <= towers.length <= 105`
- `towers[i] = [xi, yi, qi]`
- `center = [cx, cy]`
- `0 <= xi, yi, qi, cx, cy <= 105`
- `0 <= radius <= 105`

## English Statement

You are given a 2D integer array `towers`, where `towers[i] = [xi, yi, qi]` represents the coordinates `(xi, yi)` and quality factor `qi` of the `ith` tower.

You are also given an integer array `center = [cx, cy​​​​​​​]` representing your location, and an integer `radius`.

A tower is **reachable** if its **Manhattan distance** from `center` is **less than or equal** to `radius`.

Among all reachable towers:

- Return the coordinates of the tower with the **maximum** quality factor.
- If there is a tie, return the tower with the **lexicographically smallest** coordinate. If no tower is reachable, return `[-1, -1]`.

The **Manhattan Distance** between two cells `(xi, yi)` and `(xj, yj)` is `|xi - xj| + |yi - yj|`.

A coordinate `[xi, yi]` is **lexicographically smaller** than `[xj, yj]` if `xi < xj`, or `xi == xj` and `yi < yj`.

`|x|` denotes the **absolute** **value** of `x`.

**Example 1:**

**Input:** towers = \[\[1,2,5\], \[2,1,7\], \[3,1,9\]\], center = \[1,1\], radius = 2

**Output:** \[3,1\]

**Explanation:**

- Tower `[1, 2, 5]`: Manhattan distance = `|1 - 1| + |2 - 1| = 1`, reachable.
- Tower `[2, 1, 7]`: Manhattan distance = `|2 - 1| + |1 - 1| = 1`, reachable.
- Tower `[3, 1, 9]`: Manhattan distance = `|3 - 1| + |1 - 1| = 2`, reachable.

All towers are reachable. The maximum quality factor is 9, which corresponds to tower `[3, 1]`.

**Example 2:**

**Input:** towers = \[\[1,3,4\], \[2,2,4\], \[4,4,7\]\], center = \[0,0\], radius = 5

**Output:** \[1,3\]

**Explanation:**

- Tower `[1, 3, 4]`: Manhattan distance = `|1 - 0| + |3 - 0| = 4`, reachable.
- Tower `[2, 2, 4]`: Manhattan distance = `|2 - 0| + |2 - 0| = 4`, reachable.
- Tower `[4, 4, 7]`: Manhattan distance = `|4 - 0| + |4 - 0| = 8`, not reachable.

Among the reachable towers, the maximum quality factor is 4. Both `[1, 3]` and `[2, 2]` have the same quality, so the lexicographically smaller coordinate is `[1, 3]`.

**Example 3:**

**Input:** towers = \[\[5,6,8\], \[0,3,5\]\], center = \[1,2\], radius = 1

**Output:** \[-1,-1\]

**Explanation:**

- Tower `[5, 6, 8]`: Manhattan distance = `|5 - 1| + |6 - 2| = 8`, not reachable.
- Tower `[0, 3, 5]`: Manhattan distance = `|0 - 1| + |3 - 2| = 2`, not reachable.

No tower is reachable within the given radius, so `[-1, -1]` is returned.

**Constraints:**

- `1 <= towers.length <= 105`
- `towers[i] = [xi, yi, qi]`
- `center = [cx, cy]`
- `0 <= xi, yi, qi, cx, cy <= 105`​​​​​​​
- `0 <= radius <= 105`

## Hints

- Iterate through all towers and compute the Manhattan distance `abs(xi - cx) + abs(yi - cy)`.
- Consider only towers with distance less than or equal to `radius`.
- Track the reachable tower with the highest `qi`; break ties using lexicographical order on `[xi, yi]`.
- If no tower is reachable, return `[-1, -1]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def bestTower(self, towers: List[List[int]], center: List[int], radius: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> bestTower(vector<vector<int>>& towers, vector<int>& center, int radius) {
        
    }
};
```
