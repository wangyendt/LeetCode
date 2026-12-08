---
id: "4020"
slug: "elevator-requests-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","simulation"]
ac_rate: 87.27366787377134
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/elevator-requests-i/"
leetcode_com_url: "https://leetcode.com/problems/elevator-requests-i/"
---

# 4020. 电梯请求 I / Elevator Requests I

## 中文题目

给你一个整数 `n` ，表示一栋楼房的楼层数，楼层编号从 0 到 `n - 1` 。

同时给你一个整数数组 `requests` ，其中 `requests` 表示楼层请求的序列。

一部电梯初始在 0 层，遵循以下规则：

- 电梯每秒移动一层。
- 电梯按给定的顺序处理请求。
- 如果电梯已经在请求的楼层，则不需要移动。
- 处理完一个请求后，电梯立即开始向下一个请求的楼层移动。

返回处理所有请求所需的 **总时间** （以秒为单位）。

**示例 1：**

**输入：** n = 5, requests = \[2,1,4,3\]

**输出：** 7

**解释：**

- `requests[0] = 2`：从 0 层移动到 2 层需要 2 秒。
- `requests[1] = 1`：从 2 层移动到 1 层需要 1 秒。
- `requests[2] = 4`：从 1 层移动到 4 层需要 3 秒。
- `requests[3] = 3`：从 4 层移动到 3 层需要 1 秒。

所需的总时间是 `2 + 1 + 3 + 1 = 7` 秒。

**示例 2：**

**输入：** n = 3, requests = \[2,0,0\]

**输出：** 4

**解释：**

- `requests[0] = 2`：从 0 层移动到 2 层需要 2 秒。
- `requests[1] = 0`：从 2 层移动到 0 层需要 2 秒。
- `requests[2] = 0`：不需要移动。

所需的总时间是 `2 + 2 + 0 = 4` 秒。

**提示：**

- `1 <= n <= 100`
- `1 <= requests.length <= 100`
- `0 <= requests[i] <= n - 1`

## English Statement

You are given an integer `n` denoting the number of floors in a building, where the floors are numbered from 0 to `n - 1`.

You are also given an integer array `requests`, where `requests` represents the sequence of floor requests.

An elevator starts at floor 0 and follows these rules:

- The elevator moves one floor per second.
- The elevator serves requests in the given order.
- If the elevator is already on the requested floor, no movement is needed.
- After serving a request, the elevator immediately starts moving toward the next request.

Return the **total time** in seconds required to serve all requests.

**Example 1:**

**Input:** n = 5, requests = \[2,1,4,3\]

**Output:** 7

**Explanation:**

- `requests[0] = 2`: Moving from floor 0 to floor 2 takes 2 seconds.
- `requests[1] = 1`: Moving from floor 2 to floor 1 takes 1 second.
- `requests[2] = 4`: Moving from floor 1 to floor 4 takes 3 seconds.
- `requests[3] = 3`: Moving from floor 4 to floor 3 takes 1 second.

The total time required is `2 + 1 + 3 + 1 = 7` seconds.

**Example 2:**

**Input:** n = 3, requests = \[2,0,0\]

**Output:** 4

**Explanation:**

- `requests[0] = 2`: Moving from floor 0 to floor 2 takes 2 seconds.
- `requests[1] = 0`: Moving from floor 2 to floor 0 takes 2 seconds.
- `requests[2] = 0`: No movement is needed.

The total time required is `2 + 2 + 0 = 4` seconds.

**Constraints:**

- `1 <= n <= 100`
- `1 <= requests.length <= 100`
- `0 <= requests[i] <= n - 1`

## Hints

- Keep track of the elevator's current floor, starting from floor 0.
- For each requested floor, add the absolute difference between it and the current floor to the answer, then update the current floor.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def elevatorRequests(self, n: int, requests: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int elevatorRequests(int n, vector<int>& requests) {
        
    }
};
```
