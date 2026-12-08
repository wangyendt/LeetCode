---
id: "4025"
slug: "minimize-the-maximum-waiting-time-at-synchronized-traffic-lights"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 72.60095527572732
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimize-the-maximum-waiting-time-at-synchronized-traffic-lights/"
leetcode_com_url: "https://leetcode.com/problems/minimize-the-maximum-waiting-time-at-synchronized-traffic-lights/"
---

# 4025. 交通灯的最大等待时间 / Minimize the Maximum Waiting Time at Synchronized Traffic Lights

## 中文题目

给你一个整数 `period` 和一个整数数组 `lights`，其中 `lights[i]` 表示第 `ith` 个交通信号灯绿灯阶段的持续时间（单位为秒）。

在时间 0，所有交通信号灯均从绿灯阶段开始运行。它们的周期是同步的：所有交通信号灯会同时开始新的周期，并且每个周期的持续时间**恰好**为 `period` 秒。因此，第 `ith` 个交通信号灯的红灯阶段持续 `period - lights[i]` 秒。

另给你一个整数数组 `arrivalTime`，其中 `arrivalTime[j]` 表示第 `jth` 辆汽车的到达时间（单位为秒）。

每辆汽车必须被分配到**恰好一个**交通信号灯。多辆汽车可以被分配到同一个交通信号灯。绿灯亮起时，任意数量的汽车都可以同时通过同一个交通信号灯。汽车之间不会互相阻挡或造成延误。

对于被分配到第 `ith` 个交通信号灯的汽车 `j`，令 `r = arrivalTime[j] % period`。如果 `r < lights[i]`，则其等待时间为 0。否则，其等待时间为 `period - r`。

一种分配方案的**惩罚值**是所有汽车等待时间中的**最大值**。

返回一个整数，表示可能得到的**最小惩罚值**。

**示例 1：**

**输入：** period = 8, lights = \[2,3\], arrivalTime = \[2,5,8,11\]

**输出：** 5

**解释：**

一种最优方案如下：

- 将 `arrivalTime[0]` 分配给满足 `lights[1] = 3` 的交通信号灯。此时，`r = 2 % 8 = 2`。由于 `2 < 3`，等待时间为 0。
- 将 `arrivalTime[1]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 5 % 8 = 5`。由于 `5 >= 2`，等待时间为 `8 - 5 = 3`。
- 将 `arrivalTime[2]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 8 % 8 = 0`。由于 `0 < 2`，等待时间为 0。
- 将 `arrivalTime[3]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 11 % 8 = 3`。由于 `3 >= 2`，等待时间为 `8 - 3 = 5`。

该分配方案的惩罚值为 5，这是可能得到的最小值。也可能存在其他最优分配方案。

**示例 2：**

**输入：** period = 10, lights = \[3,6,8\], arrivalTime = \[4,9,15\]

**输出：** 1

**解释：**

一种最优方案如下：

- 将 `arrivalTime[0]` 分配给满足 `lights[2] = 8` 的交通信号灯。此时，`r = 4 % 10 = 4`。由于 `4 < 8`，等待时间为 0。
- 将 `arrivalTime[1]` 分配给满足 `lights[2] = 8` 的交通信号灯。此时，`r = 9 % 10 = 9`。由于 `9 >= 8`，等待时间为 `10 - 9 = 1`。
- 将 `arrivalTime[2]` 分配给满足 `lights[2] = 8` 的交通信号灯。此时，`r = 15 % 10 = 5`。由于 `5 < 8`，等待时间为 0。

该分配方案的惩罚值为 1，这是可能得到的最小值。

**示例 3：**

**输入：** period = 5, lights = \[2\], arrivalTime = \[2,3,4,5,6\]

**输出：** 3

**解释：**

一种最优方案如下：

- 将 `arrivalTime[0]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 2 % 5 = 2`。由于 `2 >= 2`，等待时间为 `5 - 2 = 3`。
- 将 `arrivalTime[1]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 3 % 5 = 3`。由于 `3 >= 2`，等待时间为 `5 - 3 = 2`。
- 将 `arrivalTime[2]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 4 % 5 = 4`。由于 `4 >= 2`，等待时间为 `5 - 4 = 1`。
- 将 `arrivalTime[3]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 5 % 5 = 0`。由于 `0 < 2`，等待时间为 0。
- 将 `arrivalTime[4]` 分配给满足 `lights[0] = 2` 的交通信号灯。此时，`r = 6 % 5 = 1`。由于 `1 < 2`，等待时间为 0。

该分配方案的惩罚值为 3，这是可能得到的最小值。

**提示：**

- `2 <= period <= 109`
- `1 <= lights.length <= 104`
- `1 <= lights[i] <= period - 1`
- `1 <= arrivalTime.length <= 105`
- `1 <= arrivalTime[i] <= 109`

## English Statement

You are given an integer `period` and an integer array `lights`, where `lights[i]` is the duration, in seconds, of the green phase of the `ith` traffic light.

At time 0, every traffic light starts at the beginning of its green phase. Their cycles are synchronized: every traffic light starts a new cycle at the same time, and every cycle lasts **exactly** `period` seconds. Therefore, the red phase of the `ith` traffic light lasts for `period - lights[i]` seconds.

You are also given an integer array `arrivalTime`, where `arrivalTime[j]` is the arrival time, in seconds, of the `jth` car.

Each car must be assigned to **exactly** one traffic light. Multiple cars may be assigned to the same traffic light. Any number of cars may cross the same traffic light simultaneously while it is green. Cars do not block or delay one another.

For a car `j` assigned to the `ith` traffic light, let `r = arrivalTime[j] % period`. If `r < lights[i]`, its waiting time is 0. Otherwise, its waiting time is `period - r`.

The **penalty** of an assignment is the **maximum** waiting time among all cars.

Return an integer denoting the **minimum possible penalty**.

**Example 1:**

**Input:** period = 8, lights = \[2,3\], arrivalTime = \[2,5,8,11\]

**Output:** 5

**Explanation:**

One optimal solution is:

- Assign `arrivalTime[0]` to the traffic light with `lights[1] = 3`. Here, `r = 2 % 8 = 2`. Since `2 < 3`, the waiting time is 0.
- Assign `arrivalTime[1]` to the traffic light with `lights[0] = 2`. Here, `r = 5 % 8 = 5`. Since `5 >= 2`, the waiting time is `8 - 5 = 3`.
- Assign `arrivalTime[2]` to the traffic light with `lights[0] = 2`. Here, `r = 8 % 8 = 0`. Since `0 < 2`, the waiting time is 0.
- Assign `arrivalTime[3]` to the traffic light with `lights[0] = 2`. Here, `r = 11 % 8 = 3`. Since `3 >= 2`, the waiting time is `8 - 3 = 5`.

The penalty of this assignment is 5, which is the minimum possible. Other optimal assignments may exist.

**Example 2:**

**Input:** period = 10, lights = \[3,6,8\], arrivalTime = \[4,9,15\]

**Output:** 1

**Explanation:**

One optimal solution is:

- Assign `arrivalTime[0]` to the traffic light with `lights[2] = 8`. Here, `r = 4 % 10 = 4`. Since `4 < 8`, the waiting time is 0.
- Assign `arrivalTime[1]` to the traffic light with `lights[2] = 8`. Here, `r = 9 % 10 = 9`. Since `9 >= 8`, the waiting time is `10 - 9 = 1`.
- Assign `arrivalTime[2]` to the traffic light with `lights[2] = 8`. Here, `r = 15 % 10 = 5`. Since `5 < 8`, the waiting time is 0.

The penalty of this assignment is 1, which is the minimum possible.

**Example 3:**

**Input:** period = 5, lights = \[2\], arrivalTime = \[2,3,4,5,6\]

**Output:** 3

**Explanation:**

One optimal solution is:

- Assign `arrivalTime[0]` to the traffic light with `lights[0] = 2`. Here, `r = 2 % 5 = 2`. Since `2 >= 2`, the waiting time is `5 - 2 = 3`.
- Assign `arrivalTime[1]` to the traffic light with `lights[0] = 2`. Here, `r = 3 % 5 = 3`. Since `3 >= 2`, the waiting time is `5 - 3 = 2`.
- Assign `arrivalTime[2]` to the traffic light with `lights[0] = 2`. Here, `r = 4 % 5 = 4`. Since `4 >= 2`, the waiting time is `5 - 4 = 1`.
- Assign `arrivalTime[3]` to the traffic light with `lights[0] = 2`. Here, `r = 5 % 5 = 0`. Since `0 < 2`, the waiting time is 0.
- Assign `arrivalTime[4]` to the traffic light with `lights[0] = 2`. Here, `r = 6 % 5 = 1`. Since `1 < 2`, the waiting time is 0.

The penalty of this assignment is 3, which is the minimum possible.

**Constraints:**

- `2 <= period <= 109`
- `1 <= lights.length <= 104`
- `1 <= lights[i] <= period - 1`
- `1 <= arrivalTime.length <= 105`
- `1 <= arrivalTime[i] <= 109`

## Hints

- Since traffic lights have no capacity restriction, each car can choose its traffic light independently.
- Let `maxGreen` be the maximum value in `lights`. A car with `r = arrivalTime[j] % period` can have waiting time 0 if and only if `r < maxGreen`.
- Otherwise, every traffic light is red when the car arrives, and its waiting time is `period - r`. Take the maximum waiting time over all cars.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minPenalty(self, period: int, lights: list[int], arrivalTime: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minPenalty(int period, vector<int>& lights, vector<int>& arrivalTime) {
        
    }
};
```
