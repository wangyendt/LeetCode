---
id: "4027"
slug: "elevator-requests-iii"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming","bitmask","sorting"]
ac_rate: 66.74987518721917
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/elevator-requests-iii/"
leetcode_com_url: "https://leetcode.com/problems/elevator-requests-iii/"
---

# 4027. 电梯请求 III / Elevator Requests III

## 中文题目

给你一个整数 `n` 表示一栋建筑的楼层数，楼层编号从 0 到 `n - 1` 。

同时给你一个整数 `start` ，表示电梯的起始楼层，以及一个二维整数数组 `requests` ，其中 `requests[i] = [arrivali, floori]` 表示在时间 `arrivali` 发出了一个前往楼层 `floori` 的请求。

在时间 0 ，电梯在楼层 `start` 。

每一秒钟，电梯可以 **向上** 移动一层、**向下** 移动一层，或者 **停留** 在当前楼层。

一个请求 **只能** 在其到达时间或之后被处理；从请求到达时起，只要电梯在任意时刻位于该请求对应的楼层，该请求就会被 **立即** 处理。

返回处理所有请求所需的 **最短** 时间。

**示例 1：**

**输入：** n = 9, start = 0, requests = \[\[0,8\],\[6,5\]\]

**输出：** 9

**解释：**

- 从楼层 0（`start`）移动到楼层 5（`requests[1][1]`）需要 5 秒，在时间 5 到达。由于 `requests[1][0] = 6`，等待到时间 6 再处理该请求。
- 从楼层 5 移动到楼层 8（`requests[0][1]`）需要 3 秒，在时间 9 处理该请求。

因此，所有请求都在时间 9 被处理完。

**示例 2：**

**输入：** n = 8, start = 5, requests = \[\[1,7\],\[7,3\]\]

**输出：** 7

**解释：**

- 从楼层 5（`start`）移动到楼层 7（`requests[0][1]`）需要 2 秒，在时间 2 到达。由于 `requests[0][0] = 1` 已经过去，因此楼层 7 的请求在时间 2 被处理。
- 从楼层 7 移动到楼层 3（`requests[1][1]`）需要 4 秒，在时间 6 到达。由于 `requests[1][0] = 7`，等待到时间 7 。

因此，所有请求都在时间 7 被处理完。

**示例 3：**

**输入：** n = 7, start = 3, requests = \[\[0,5\],\[0,1\],\[6,3\]\]

**输出：** 8

**解释：**

- 从楼层 3（`start`）移动到楼层 5（`requests[0][1]`）需要 2 秒，在时间 2 处理该请求。
- 从楼层 5 移动到楼层 1（`requests[1][1]`）需要 4 秒，在时间 6 处理该请求。
- 从楼层 1 移动到楼层 3（`requests[2][1]`）需要 2 秒，在时间 8 到达。该请求在 `requests[2][0] = 6` 时到达，因此楼层 3 的请求在时间 8 被处理。

因此，所有请求都在时间 8 被处理完。

**提示：**

- `1 <= n <= 109`
- `1 <= requests.length <= 16`
- `requests[i] == [arrivali, floori]`
- `0 <= arrivali <= 109`
- `0 <= start, floori <= n - 1`

## English Statement

You are given an integer `n` denoting the number of floors in a building, where the floors are numbered from 0 to `n - 1`.

You are also given an integer `start` and a 2D integer array `requests`, where `requests[i] = [arrivali, floori]` indicates that a request for `floori` is made at time `arrivali`.

At time 0, the elevator is at floor `start`.

At each second, the elevator may move **up** by 1 floor, move **down** by 1 floor, or **remain** on its current floor.

A request can be fulfilled **only** at or after its arrival time; it is fulfilled **instantly** when the elevator is on its requested floor at any time from its arrival time onward.

Return the **minimum** time needed to fulfill all requests.

**Example 1:**

**Input:** n = 9, start = 0, requests = \[\[0,8\],\[6,5\]\]

**Output:** 9

**Explanation:**

- Move from floor 0 (`start`) to floor 5 (`requests[1][1]`) in 5 seconds, reaching at time 5. Since `requests[1][0] = 6`, wait until time 6 to fulfill it.
- Move from floor 5 to floor 8 (`requests[0][1]`) in 3 seconds, fulfilling it at time 9.

Thus, all requests are fulfilled by time 9.

**Example 2:**

**Input:** n = 8, start = 5, requests = \[\[1,7\],\[7,3\]\]

**Output:** 7

**Explanation:**

- Move from floor 5 (`start`) to floor 7 (`requests[0][1]`) in 2 seconds, reaching at time 2. Since `requests[0][0] = 1` has already passed, floor 7 is fulfilled at time 2.
- Move from floor 7 to floor 3 (`requests[1][1]`) in 4 seconds, reaching at time 6. Since `requests[1][0] = 7`, wait until time 7.

Thus, all requests are fulfilled by time 7.

**Example 3:**

**Input:** n = 7, start = 3, requests = \[\[0,5\],\[0,1\],\[6,3\]\]

**Output:** 8

**Explanation:**

- Move from floor 3 (`start`) to floor 5 (`requests[0][1]`) in 2 seconds, fulfilling it at time 2.
- Move from floor 5 to floor 1 (`requests[1][1]`) in 4 seconds, fulfilling it at time 6.
- Move from floor 1 to floor 3 (`requests[2][1]`) in 2 seconds, reaching at time 8. Its request arrived at `requests[2][0] = 6`, so floor 3 is fulfilled at time 8.

Thus, all requests are fulfilled by time 8.

**Constraints:**

- `1 <= n <= 109`
- `1 <= requests.length <= 16`
- `requests[i] == [arrivali, floori]`
- `0 <= arrivali <= 109`
- `0 <= start, floori <= n - 1`

## Hints

- Since there are at most 16 requests, use bitmask dynamic programming over the set of requests already fulfilled.
- Let `dp[mask][i]` be the minimum time at which all requests in `mask` can be fulfilled with request `i` being the last one visited.
- If the elevator is at `floor[i]` at time `t` and next serves request `j`, the earliest time it can fulfill `j` is `max(t + abs(floor[i] - floor[j]), arrival[j])`.
- Initialize each single-request state similarly using the distance from `start`, then take the minimum over all states containing every request.

## Similar Questions

- [电梯请求 IV](https://leetcode.cn/problems/elevator-requests-iv/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def elevatorRequests(self, n: int, start: int, requests: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long elevatorRequests(int n, int start, vector<vector<int>>& requests) {
        
    }
};
```
