---
id: "2579"
slug: "count-total-number-of-colored-cells"
difficulty: "Medium"
category: "Algorithms"
tags: ["math"]
ac_rate: 64.92920491675743
likes: 13
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-total-number-of-colored-cells/"
leetcode_com_url: "https://leetcode.com/problems/count-total-number-of-colored-cells/"
---

# 2579. 统计染色格子数 / Count Total Number of Colored Cells

## 中文题目

有一个无穷大的二维网格图，一开始所有格子都未染色。给你一个正整数 `n` ，表示你需要执行以下步骤 `n` 分钟：

- 第一分钟，将 **任一** 格子染成蓝色。
- 之后的每一分钟，将与蓝色格子相邻的 **所有** 未染色格子染成蓝色。

下图分别是 1、2、3 分钟后的网格图。

![](https://assets.leetcode.com/uploads/2023/01/10/example-copy-2.png)

请你返回 `n` 分钟之后 **被染色的格子** 数目。

**示例 1：**

```
输入：n = 1
输出：1
解释：1 分钟后，只有 1 个蓝色的格子，所以返回 1 。
```

**示例 2：**

```
输入：n = 2
输出：5
解释：2 分钟后，有 4 个在边缘的蓝色格子和 1 个在中间的蓝色格子，所以返回 5 。
```

**提示：**

- `1 <= n <= 105`

## English Statement

There exists an infinitely large two-dimensional grid of uncolored unit cells. You are given a positive integer `n`, indicating that you must do the following routine for `n` minutes:

- At the first minute, color **any** arbitrary unit cell blue.
- Every minute thereafter, color blue **every** uncolored cell that touches a blue cell.

Below is a pictorial representation of the state of the grid after minutes 1, 2, and 3.

![](https://assets.leetcode.com/uploads/2023/01/10/example-copy-2.png)

Return *the number of **colored cells** at the end of* `n` *minutes*.

**Example 1:**

```
Input: n = 1
Output: 1
Explanation: After 1 minute, there is only 1 blue cell, so we return 1.
```

**Example 2:**

```
Input: n = 2
Output: 5
Explanation: After 2 minutes, there are 4 colored cells on the boundary and 1 in the center, so we return 5. 
```

**Constraints:**

- `1 <= n <= 105`

## Hints

- Derive a mathematical relation between total number of colored cells and the time elapsed in minutes.

## Similar Questions

- [分割圆的最少切割次数](https://leetcode.cn/problems/minimum-cuts-to-divide-a-circle/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def coloredCells(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long coloredCells(int n) {
        
    }
};
```
