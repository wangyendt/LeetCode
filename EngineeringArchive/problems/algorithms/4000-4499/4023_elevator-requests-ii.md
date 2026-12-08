---
id: "4023"
slug: "elevator-requests-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming","sorting"]
ac_rate: 49.287410926365794
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/elevator-requests-ii/"
leetcode_com_url: "https://leetcode.com/problems/elevator-requests-ii/"
---

# 4023. 电梯请求 II / Elevator Requests II

## 中文题目

给你一个整数 `n` 表示一栋建筑的楼层数，楼层编号从 0 到 `n - 1` 。

同时给你一个整数 `start` ，表示电梯的起始楼层，以及一个整数数组 `requests` ，其中 `requests[i]` 是电梯需要到达的楼层。`requests` 中的所有楼层都是 **互不相同** 的。

在时间 0 ，电梯在楼层 `start` ，所有请求都是 **同时** 发出的。

在所有请求被处理完之前的每一秒钟，电梯 **恰好** 移动一层，可以是 **向上** 也可以是 **向下** 。当电梯到达请求的楼层时，该请求会被 **立即** 处理。如果 `start` 出现在 `requests` 中，则该请求在时间 0 被处理。

对于每个未被处理的请求，每一秒钟你会受到 1 点惩罚。等价地说，在时间 `t` 处理一个请求，它对总惩罚的贡献是 `t` 。

返回处理所有请求所需的 **最小** 总惩罚。

**示例 1：**

**输入：** n = 6, start = 4, requests = \[1,5\]

**输出：** 6

**解释：**

- 从楼层 4（`start`）移动到楼层 5 需要 1 秒。楼层 5 的惩罚是 1 。
- 从楼层 5 移动到楼层 1 需要 4 秒。楼层 1 的惩罚是 5 。

因此，总惩罚是 `1 + 5 = 6` 。

**示例 2：**

**输入：** n = 8, start = 3, requests = \[3,7,1\]

**输出：** 10

**解释：**

- 楼层 3（`start`）会被立即处理。楼层 3 的惩罚是 0 。
- 从楼层 3 移动到楼层 1 需要 2 秒。楼层 1 的惩罚是 2 。
- 从楼层 1 移动到楼层 7 需要 6 秒。楼层 7 的惩罚是 8 。

因此，总惩罚是 `0 + 2 + 8 = 10` 。

**示例 3：**

**输入：** n = 10, start = 5, requests = \[0,2,9\]

**输出：** 22

**解释：**

- 从楼层 5（`start`）移动到楼层 2 需要 3 秒。楼层 2 的惩罚是 3 。
- 从楼层 2 移动到楼层 0 需要 2 秒。楼层 0 的惩罚是 5 。
- 从楼层 0 移动到楼层 9 需要 9 秒。楼层 9 的惩罚是 14 。

因此，总惩罚是 `3 + 5 + 14 = 22` 。

**提示：**

- `1 <= n <= 109`
- `1 <= requests.length <= 1500`
- `0 <= start, requests[i] <= n - 1`
- `requests` 中的所有值都是 **互不相同** 的。

## English Statement

You are given an integer `n` denoting the number of floors in a building, where the floors are numbered from 0 to `n - 1`.

You are also given an integer `start`, representing the floor where the elevator begins, and an integer array `requests`, where `requests[i]` is a floor that the elevator is requested to reach. All floors in `requests` are **distinct**.

At time 0, the elevator is on floor `start`, and all requests are made **simultaneously**.

During each second before all requests are fulfilled, the elevator moves **exactly** one floor, either **up** or **down**. A request is fulfilled **instantly** when the elevator reaches its requested floor. If `start` appears in `requests`, that request is fulfilled at time 0.

For each second that a request remains unfulfilled, you receive 1 penalty. Equivalently, a request fulfilled at time `t` contributes `t` to the total penalty.

Return the **minimum** total penalty required to fulfill all requests.

**Example 1:**

**Input:** n = 6, start = 4, requests = \[1,5\]

**Output:** 6

**Explanation:**

- Move from floor 4 (`start`) to floor 5 in 1 second. Penalty for floor 5 is 1.
- Move from floor 5 to floor 1 in 4 seconds. Penalty for floor 1 is 5.

Thus, the total penalty is `1 + 5 = 6`.

**Example 2:**

**Input:** n = 8, start = 3, requests = \[3,7,1\]

**Output:** 10

**Explanation:**

- Floor 3 (`start`) is fulfilled instantly. Penalty for floor 3 is 0.
- Move from floor 3 to floor 1 in 2 seconds. Penalty for floor 1 is 2.
- Move from floor 1 to floor 7 in 6 seconds. Penalty for floor 7 is 8.

Thus, the total penalty is `0 + 2 + 8 = 10`.

**Example 3:**

**Input:** n = 10, start = 5, requests = \[0,2,9\]

**Output:** 22

**Explanation:**

- Move from floor 5 (`start`) to floor 2 in 3 seconds. Penalty for floor 2 is 3.
- Move from floor 2 to floor 0 in 2 seconds. Penalty for floor 0 is 5.
- Move from floor 0 to floor 9 in 9 seconds. Penalty for floor 9 is 14.

Thus, the total penalty is `3 + 5 + 14 = 22`.

**Constraints:**

- `1 <= n <= 109`
- `1 <= requests.length <= 1500`
- `0 <= start, requests[i] <= n - 1`
- All values in `requests` are **distinct**.

## Hints

- Sort the requested floors. If `start` is itself requested, its request contributes 0 and can be considered already fulfilled.
- Once the elevator has visited a leftmost and rightmost floor, every requested floor between them has also been fulfilled. Therefore, use interval DP and keep track of whether the elevator is currently at the left or right endpoint of the visited interval.
- When the elevator moves a distance `d` while `k` requests are still unfulfilled, the total penalty increases by `k * d`.
- Insert `start` into the sorted positions and begin with an interval containing only `start`. From a state `[l, r]`, expand to the next requested floor on either the left or the right, updating the cost according to the current endpoint and the number of requests still unfulfilled.
- There are `O(m^2)` intervals, where `m = requests.length`, and two possible endpoint states for each interval. Use 64-bit integers for the penalty.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def elevatorRequests(self, n: int, start: int, requests: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long elevatorRequests(int n, int start, vector<int>& requests) {
        
    }
};
```
