---
id: "4009"
slug: "minimum-possible-maximum-waiting-time"
difficulty: "Hard"
category: "Algorithms"
tags: ["memoization","array","dynamic-programming"]
ac_rate: 45.09122502172024
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-possible-maximum-waiting-time/"
leetcode_com_url: "https://leetcode.com/problems/minimum-possible-maximum-waiting-time/"
---

# 4009. 最小化最大可能等待时间 / Minimum Possible Maximum Waiting Time

## 中文题目

给你一个整数数组 `demand`，其中 `demand[i]` 是第 `i` 辆车需要的燃料量。

同时给你一个长度为 2 的整数数组 `fuel`。有 **恰好** 两个加油机，编号为 0 和 1，其中 `fuel[j]` 是加油机 `j` 中可用的初始燃料量。

允许车辆按 **递增** 的下标顺序开始加油。第 0 辆车在时间 0 被允许加油，对于每个 `i > 0`，第 `i` 辆车 **恰好** 在第 `i - 1` 辆车开始加油时被允许加油。

加油过程遵循以下规则：

- 每个加油机一次 **最多** 只能服务一辆车。
- 只有当加油机空闲且剩余燃料 **至少** 为 `demand[i]` 时，车辆才能在该加油机开始加油。
- 汽车等待所选加油机空闲后 **立即** 开始加油。它不能切换加油机或在所选加油机空闲后故意等待。
- 给一辆车加油需要 `demand[i]` 秒，并将该加油机的剩余燃料减少 `demand[i]`。
- 一旦开始，加油过程不能被中断。
- 当两个加油机都空闲时，如果没有任何一个加油机的剩余燃料 **至少** 为 `demand[i]`，则过程终止，且无法再服务更多车辆。

车辆的 **等待时间** 是从它被允许开始加油到实际开始加油之间的时间。

在 **最大化** 被服务车辆数量的所有分配方案中，返回所有被服务车辆中 **最大** 等待时间的 **最小** 可能值。如果没有车辆可以被服务，返回 -1。

**示例 1：**

**输入：** demand = \[6,8,4,6,5\], fuel = \[16,13\]

**输出：** 6

**解释：**

| 车辆 | 被允许的时间 | 开始加油的时间 | 使用的加油机 | 开始前的剩余燃料<br> （加油机 0，加油机 1） | 等待时间 |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | (16, 13) | 0 |
| 1 | 0 | 0 | 1 | (10, 13) | 0 |
| 2 | 0 | 6 | 0 | (10, 5) | 6 |
| 3 | 6 | 10 | 0 | (6, 5) | 4 |
| 4 | 10 | 10 | 1 | (0, 5) | 0 |

因此，所有 5 辆车都得到了服务，最大等待时间为 6。

为了服务所有 5 辆车，加油机 0 必须服务 `demand` 为 6、4 和 6 的车辆，而加油机 1 必须服务 `demand` 为 8 和 5 的车辆。因此，车辆 2 必须等到时间 6 才能让加油机 0 空闲，所以任何服务所有 5 辆车的分配方案，其最大等待时间都不可能小于 6。

**示例 2：**

**输入：** demand = \[10,15\], fuel = \[12,17\]

**输出：** 0

**解释：**

- 在时间 0，车辆 0 被允许，并开始使用加油机 0 加油。
- 车辆 1 在时间 0（当车辆 0 开始时）被允许，并立即开始使用加油机 1 加油。
- 两辆车都无需等待就开始加油，所以最大等待时间是 0。

**示例 3：**

**输入：** demand = \[10,5\], fuel = \[8,8\]

**输出：** -1

**解释：**

- 在时间 0，车辆 0 被允许。然而，没有任何一个加油机有足够的燃料来服务它，所以过程立即终止。
- 没有车辆被服务，所以答案是 -1。

**提示：**

- `1 <= demand.length <= 50`
- `1 <= demand[i] <= 20`
- `fuel.length == 2`
- `1 <= fuel[i] <= 50`

## English Statement

You are given an integer array `demand`, where `demand[i]` is the amount of fuel required by the `ith` car.

You are also given an integer array `fuel` of length 2. There are **exactly** two fuel dispensers, numbered 0 and 1, where `fuel[j]` is the initial amount of fuel available in dispenser `j`.

Cars are allowed to start refueling in **increasing** index order. Car 0 becomes allowed at time 0, and for each `i > 0`, car `i` becomes allowed **exactly** when car `i - 1` starts refueling.

The refueling process follows these rules:

- Each dispenser can serve **at most** one car at a time.
- When a car becomes allowed, you must choose a dispenser with **at least** `demand[i]` fuel remaining. If both dispensers have enough fuel remaining, you may choose **either** of them, regardless of when they become free.
- The car waits until the chosen dispenser becomes free and starts refueling **immediately**. It cannot switch dispensers or intentionally wait after the chosen dispenser becomes free.
- When a car starts refueling, the remaining fuel in the chosen dispenser decreases by `demand[i]`, and the dispenser remains occupied for `demand[i]` seconds.
- Once started, refueling cannot be interrupted.
- If neither dispenser has at least `demand[i]` fuel remaining when car `i` becomes allowed, the process terminates and no further cars can be served.

The **waiting time** of a car is the time between when it becomes allowed to start refueling and when it actually starts.

Return the **minimum** possible value of the **maximum** waiting time among all served cars over all assignments that **maximize** the number of served cars. If no car can be served, return -1.

**Example 1:**

**Input:** demand = \[6,8,4,6,5\], fuel = \[16,13\]

**Output:** 6

**Explanation:**

The following assignment serves all five cars:

| Car | Becomes allowed at | Starts refueling at | Dispenser used | Remaining fuel before start<br> (dispenser 0, dispenser 1) | Waiting time |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | (16, 13) | 0 |
| 1 | 0 | 0 | 1 | (10, 13) | 0 |
| 2 | 0 | 6 | 0 | (10, 5) | 6 |
| 3 | 6 | 10 | 0 | (6, 5) | 4 |
| 4 | 10 | 10 | 1 | (0, 5) | 0 |

Thus, all five cars are served, and the maximum waiting time is 6.

To serve all five cars, dispenser 0 must serve the cars with demands 6, 4, and 6, while dispenser 1 must serve the cars with demands 8 and 5. Therefore, car 2 must wait until time 6 for dispenser 0 to become free, so no assignment serving all five cars can have a maximum waiting time less than 6.

**Example 2:**

**Input:** demand = \[10,15\], fuel = \[12,17\]

**Output:** 0

**Explanation:**

- At time 0, Car 0 becomes allowed and starts refuelling using dispenser 0.
- Car 1 becomes allowed at time 0 (when Car 0 starts) and immediately starts refuelling using dispenser 1.
- Both cars start without waiting, so the maximum waiting time is 0.

**Example 3:**

**Input:** demand = \[10,5\], fuel = \[8,8\]

**Output:** -1

**Explanation:**

- At time 0, Car 0 becomes allowed. However, neither dispenser has enough fuel to serve it, so the process terminates immediately.
- No car is served, so the answer is -1.

**Constraints:**

- `1 <= demand.length <= 50`
- `1 <= demand[i] <= 20`
- `fuel.length == 2`
- `1 <= fuel[i] <= 50`

## Hints

- Use dynamic programming over the cars in order. For each dispenser, store its remaining fuel and the time until it becomes free, measured from when the current car becomes allowed.
- If the current car is assigned to a dispenser whose remaining busy time is `wait`, its waiting time is `wait`. Decrease that dispenser's fuel and set its new busy time to `demand[i]`.
- Because the next car becomes allowed when the current car starts, subtract `wait` from the other dispenser's busy time, stopping at `0`.
- For every state, first maximize the number of cars that can be served. Among assignments serving that maximum number, minimize the maximum waiting time encountered.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minMaxWaitingTime(self, demand: List[int], fuel: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minMaxWaitingTime(vector<int>& demand, vector<int>& fuel) {
        
    }
};
```
