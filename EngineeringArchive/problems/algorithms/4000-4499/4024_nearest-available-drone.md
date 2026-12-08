---
id: "4024"
slug: "nearest-available-drone"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","enumeration"]
ac_rate: 69.07605279698303
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/nearest-available-drone/"
leetcode_com_url: "https://leetcode.com/problems/nearest-available-drone/"
---

# 4024. 最近的可用无人机 / Nearest Available Drone

## 中文题目

给你一个二维整数数组 `drones`，其中 `drones[i] = [xi, yi, rangei]` 表示第 `ith` 架无人机的横坐标、纵坐标和飞行范围。

另给你一个整数数组 `target = [tx, ty]`，表示目标的坐标。

如果无人机 `drones[i]` 的坐标与目标坐标之间的**曼哈顿距离****小于或等于**其 `rangei`，则该无人机能够到达目标。

返回能够到达目标且与目标之间**曼哈顿距离最小**的无人机的**下标**。如果存在多个符合条件的无人机，则返回其中**最小的下标**。如果没有无人机能够到达目标，则返回 -1。

两个坐标 `(xi, yi)` 和 `(xj, yj)` 之间的**曼哈顿距离**为 `|xi - xj| + |yi - yj|`。

**示例 1：**

**输入：** drones = \[\[0,0,8\],\[2,2,9\]\], target = \[3,4\]

**输出：** 1

**解释：**

- `drones[0]` 与 `target` 之间的距离为 `|0 - 3| + |0 - 4| = 7`，没有超出其飞行范围 8。
- `drones[1]` 与 `target` 之间的距离为 `|2 - 3| + |2 - 4| = 3`，没有超出其飞行范围 9。
- 由于 `drones[1]` 是距离目标最近的无人机，因此答案为 1。

**示例 2：**

**输入：** drones = \[\[2,1,5\],\[4,4,5\],\[6,6,8\]\], target = \[5,5\]

**输出：** 1

**解释：**

- `drones[0]` 与 `target` 之间的距离为 `|2 - 5| + |1 - 5| = 7`，大于其飞行范围 5。
- `drones[1]` 与 `target` 之间的距离为 `|4 - 5| + |4 - 5| = 2`，没有超出其飞行范围 5。
- `drones[2]` 与 `target` 之间的距离为 `|6 - 5| + |6 - 5| = 2`，没有超出其飞行范围 8。
- `drones[1]` 和 `drones[2]` 都是距离目标最近的无人机。由于需要返回最小下标，因此答案为 1。

**示例 3：**

**输入：** drones = \[\[4,4,5\]\], target = \[8,6\]

**输出：** -1

**解释：**

- `drones[0]` 与 `target` 之间的距离为 `|4 - 8| + |4 - 6| = 6`，大于其飞行范围 5。
- 没有无人机能够到达目标，因此答案为 -1。

**提示：**

- `1 <= drones.length <= 100`
- `drones[i] = [xi, yi, rangei]`
- `target = [tx, ty]`
- `-25 <= xi, yi, tx, ty <= 25`
- `1 <= rangei <= 100`

## English Statement

You are given a 2D integer array `drones`, where `drones[i] = [xi, yi, rangei]` represents the x-coordinate, y-coordinate, and travel range of the `ith` drone.

You are also given an integer array `target = [tx, ty]`, representing the coordinates of the target.

A drone `drones[i]` can reach the target if the Manhattan distance between its coordinates and the target coordinates is **less than or equal** to its `rangei`.

Return the **index** of the reachable drone with the **minimum Manhattan distance** to the target. If there is a tie, return the **smallest index**. If no drone can reach the target, return `-1`.

**Example 1:**

**Input:** drones = \[\[0,0,8\],\[2,2,9\]\], target = \[3,4\]

**Output:** 1

**Explanation:**

- The distance between `drones[0]` and `target` is `|0 - 3| + |0 - 4| = 7`, which is within its range of 8.
- The distance between `drones[1]` and `target` is `|2 - 3| + |2 - 4| = 3`, which is within its range of 9.
- Since `drones[1]` is the nearest drone, the answer is 1.

**Example 2:**

**Input:** drones = \[\[2,1,5\],\[4,4,5\],\[6,6,8\]\], target = \[5,5\]

**Output:** 1

**Explanation:**

- The distance between `drones[0]` and `target` is `|2 - 5| + |1 - 5| = 7`, which is greater than its range of 5.
- The distance between `drones[1]` and `target` is `|4 - 5| + |4 - 5| = 2`, which is within its range of 5.
- The distance between `drones[2]` and `target` is `|6 - 5| + |6 - 5| = 2`, which is within its range of 8.
- Both `drones[1]` and `drones[2]` are the nearest drones. Since we should return the smallest index, the answer is 1.

**Example 3:**

**Input:** drones = \[\[4,4,5\]\], target = \[8,6\]

**Output:** -1

**Explanation:**

- The distance between `drones[0]` and `target` is `|4 - 8| + |4 - 6| = 6`, which is greater than its range of 5.
- No drone can reach the target, so the answer is -1.

**Constraints:**

- `1 <= drones.length <= 100`
- `drones[i] = [xi, yi, rangei]`
- `target = [tx, ty]`
- `-25 <= xi, yi, tx, ty <= 25`
- `1 <= rangei <= 100`

## Hints

- For each drone, compute its Manhattan distance to `target` and check whether it is at most the drone's range.
- Among all reachable drones, keep the one with the smallest distance. If two distances are equal, keep the smaller index.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def nearestDrone(self, drones: list[list[int]], target: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int nearestDrone(vector<vector<int>>& drones, vector<int>& target) {
        
    }
};
```
