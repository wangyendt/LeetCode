---
id: "3208"
slug: "alternating-groups-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","sliding-window"]
ac_rate: 56.96453484103091
likes: 42
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/alternating-groups-ii/"
leetcode_com_url: "https://leetcode.com/problems/alternating-groups-ii/"
---

# 3208. 交替组 II / Alternating Groups II

## 中文题目

给你一个整数数组 `colors` 和一个整数 `k` ，`colors`表示一个由红色和蓝色瓷砖组成的环，第 `i` 块瓷砖的颜色为 `colors[i]` ：

- `colors[i] == 0` 表示第 `i` 块瓷砖的颜色是 **红色** 。
- `colors[i] == 1` 表示第 `i` 块瓷砖的颜色是 **蓝色** 。

环中连续 `k` 块瓷砖的颜色如果是 **交替** 颜色（也就是说除了第一块和最后一块瓷砖以外，中间瓷砖的颜色与它 **左边** 和 **右边** 的颜色都不同），那么它被称为一个 **交替** 组。

请你返回 **交替** 组的数目。

**注意** ，由于 `colors` 表示一个 **环** ，**第一块** 瓷砖和 **最后一块** 瓷砖是相邻的。

**示例 1：**

**输入：**colors = \[0,1,0,1,0\], k = 3

**输出：**3

**解释：**

![](https://assets.leetcode.com/uploads/2024/06/19/screenshot-2024-05-28-183519.png)

交替组包括：

**![](https://assets.leetcode.com/uploads/2024/05/28/screenshot-2024-05-28-182448.png)**![](https://assets.leetcode.com/uploads/2024/05/28/screenshot-2024-05-28-182844.png)**![](https://assets.leetcode.com/uploads/2024/05/28/screenshot-2024-05-28-183057.png)**

**示例 2：**

**输入：**colors = \[0,1,0,0,1,0,1\], k = 6

**输出：**2

**解释：**

![](https://assets.leetcode.com/uploads/2024/06/19/screenshot-2024-05-28-183907.png)

交替组包括：

**![](https://assets.leetcode.com/uploads/2024/06/19/screenshot-2024-05-28-184128.png)**![](https://assets.leetcode.com/uploads/2024/06/19/screenshot-2024-05-28-184240.png)

**示例 3：**

**输入：**colors = \[1,1,0,1\], k = 4

**输出：**0

**解释：**

![](https://assets.leetcode.com/uploads/2024/06/19/screenshot-2024-05-28-184516.png)

**提示：**

- `3 <= colors.length <= 105`
- `0 <= colors[i] <= 1`
- `3 <= k <= colors.length`

## English Statement

There is a circle of red and blue tiles. You are given an array of integers `colors` and an integer `k`. The color of tile `i` is represented by `colors[i]`:

- `colors[i] == 0` means that tile `i` is **red**.
- `colors[i] == 1` means that tile `i` is **blue**.

An **alternating** group is every `k` contiguous tiles in the circle with **alternating** colors (each tile in the group except the first and last one has a different color from its **left** and **right** tiles).

Return the number of **alternating** groups.

**Note** that since `colors` represents a **circle**, the **first** and the **last** tiles are considered to be next to each other.

**Example 1:**

**Input:** colors = \[0,1,0,1,0\], k = 3

**Output:** 3

**Explanation:**

**![](https://assets.leetcode.com/uploads/2024/06/19/screenshot-2024-05-28-183519.png)**

Alternating groups:

![](https://assets.leetcode.com/uploads/2024/05/28/screenshot-2024-05-28-182448.png)![](https://assets.leetcode.com/uploads/2024/05/28/screenshot-2024-05-28-182844.png)![](https://assets.leetcode.com/uploads/2024/05/28/screenshot-2024-05-28-183057.png)

**Example 2:**

**Input:** colors = \[0,1,0,0,1,0,1\], k = 6

**Output:** 2

**Explanation:**

**![](https://assets.leetcode.com/uploads/2024/06/19/screenshot-2024-05-28-183907.png)**

Alternating groups:

![](https://assets.leetcode.com/uploads/2024/06/19/screenshot-2024-05-28-184128.png)![](https://assets.leetcode.com/uploads/2024/06/19/screenshot-2024-05-28-184240.png)

**Example 3:**

**Input:** colors = \[1,1,0,1\], k = 4

**Output:** 0

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/06/19/screenshot-2024-05-28-184516.png)

**Constraints:**

- `3 <= colors.length <= 105`
- `0 <= colors[i] <= 1`
- `3 <= k <= colors.length`

## Hints

- Try to find a tile that has the same color as its next tile (if it exists).
- Then try to find maximal alternating groups by starting a single for loop from that tile.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numberOfAlternatingGroups(self, colors: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfAlternatingGroups(vector<int>& colors, int k) {
        
    }
};
```
