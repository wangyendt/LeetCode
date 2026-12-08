---
id: "3206"
slug: "alternating-groups-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","sliding-window"]
ac_rate: 80.08481086562395
likes: 25
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/alternating-groups-i/"
leetcode_com_url: "https://leetcode.com/problems/alternating-groups-i/"
---

# 3206. 交替组 I / Alternating Groups I

## 中文题目

给你一个整数数组 `colors` ，它表示一个由红色和蓝色瓷砖组成的环，第 `i` 块瓷砖的颜色为 `colors[i]` ：

- `colors[i] == 0` 表示第 `i` 块瓷砖的颜色是 **红色** 。
- `colors[i] == 1` 表示第 `i` 块瓷砖的颜色是 **蓝色** 。

环中连续 3 块瓷砖的颜色如果是 **交替** 颜色（也就是说中间瓷砖的颜色与它 **左边** 和 **右边** 的颜色都不同），那么它被称为一个 **交替** 组。

请你返回 **交替** 组的数目。

**注意** ，由于 `colors` 表示一个 **环** ，**第一块** 瓷砖和 **最后一块** 瓷砖是相邻的。

**示例 1：**

**输入：**colors = \[1,1,1\]

**输出：**0

**解释：**

![](https://assets.leetcode.com/uploads/2024/05/16/image_2024-05-16_23-53-171.png)

**示例 2：**

**输入：**colors = \[0,1,0,0,1\]

**输出：**3

**解释：**

![](https://assets.leetcode.com/uploads/2024/05/16/image_2024-05-16_23-47-491.png)

交替组包括：

**![](https://assets.leetcode.com/uploads/2024/05/16/image_2024-05-16_23-50-441.png)**![](https://assets.leetcode.com/uploads/2024/05/16/image_2024-05-16_23-48-211.png)**![](https://assets.leetcode.com/uploads/2024/05/16/image_2024-05-16_23-49-351.png)**

**提示：**

- `3 <= colors.length <= 100`
- `0 <= colors[i] <= 1`

## English Statement

There is a circle of red and blue tiles. You are given an array of integers `colors`. The color of tile `i` is represented by `colors[i]`:

- `colors[i] == 0` means that tile `i` is **red**.
- `colors[i] == 1` means that tile `i` is **blue**.

Every 3 contiguous tiles in the circle with **alternating** colors (the middle tile has a different color from its **left** and **right** tiles) is called an **alternating** group.

Return the number of **alternating** groups.

**Note** that since `colors` represents a **circle**, the **first** and the **last** tiles are considered to be next to each other.

**Example 1:**

**Input:** colors = \[1,1,1\]

**Output:** 0

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/05/16/image_2024-05-16_23-53-171.png)

**Example 2:**

**Input:** colors = \[0,1,0,0,1\]

**Output:** 3

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/05/16/image_2024-05-16_23-47-491.png)

Alternating groups:

**![](https://assets.leetcode.com/uploads/2024/05/16/image_2024-05-16_23-50-441.png)**![](https://assets.leetcode.com/uploads/2024/05/16/image_2024-05-16_23-48-211.png)**![](https://assets.leetcode.com/uploads/2024/05/16/image_2024-05-16_23-49-351.png)**

**Constraints:**

- `3 <= colors.length <= 100`
- `0 <= colors[i] <= 1`

## Hints

- For each tile, check that the previous and the next tile have different colors from that tile or not.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numberOfAlternatingGroups(self, colors: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfAlternatingGroups(vector<int>& colors) {
        
    }
};
```
