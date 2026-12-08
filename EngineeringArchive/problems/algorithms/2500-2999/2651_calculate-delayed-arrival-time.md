---
id: "2651"
slug: "calculate-delayed-arrival-time"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 84.42994292069412
likes: 88
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/calculate-delayed-arrival-time/"
leetcode_com_url: "https://leetcode.com/problems/calculate-delayed-arrival-time/"
---

# 2651. 计算列车到站时间 / Calculate Delayed Arrival Time

## 中文题目

给你一个正整数 `arrivalTime` 表示列车正点到站的时间（单位：小时），另给你一个正整数 `delayedTime` 表示列车延误的小时数。

返回列车实际到站的时间。

注意，该问题中的时间采用 24 小时制。

**示例 1：**

```
输入：arrivalTime = 15, delayedTime = 5 
输出：20 
解释：列车正点到站时间是 15:00 ，延误 5 小时，所以列车实际到站的时间是 15 + 5 = 20（20:00）。
```

**示例 2：**

```
输入：arrivalTime = 13, delayedTime = 11
输出：0
解释：列车正点到站时间是 13:00 ，延误 11 小时，所以列车实际到站的时间是 13 + 11 = 24（在 24 小时制中表示为 00:00 ，所以返回 0）。
```

**提示：**

- `1 <= arrivaltime < 24`
- `1 <= delayedTime <= 24`

## English Statement

You are given a positive integer `arrivalTime` denoting the arrival time of a train in hours, and another positive integer `delayedTime` denoting the amount of delay in hours.

Return *the time when the train will arrive at the station.*

Note that the time in this problem is in 24-hours format.

**Example 1:**

```
Input: arrivalTime = 15, delayedTime = 5 
Output: 20 
Explanation: Arrival time of the train was 15:00 hours. It is delayed by 5 hours. Now it will reach at 15+5 = 20 (20:00 hours).
```

**Example 2:**

```
Input: arrivalTime = 13, delayedTime = 11
Output: 0
Explanation: Arrival time of the train was 13:00 hours. It is delayed by 11 hours. Now it will reach at 13+11=24 (Which is denoted by 00:00 in 24 hours format so return 0).
```

**Constraints:**

- `1 <= arrivaltime < 24`
- `1 <= delayedTime <= 24`

## Hints

- Use the modulo operator to handle the case when the arrival time plus the delayed time goes beyond 24 hours.
- If the arrival time plus the delayed time is greater than or equal to 24, you can also subtract 24 to get the time in the 24-hour format.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findDelayedArrivalTime(self, arrivalTime: int, delayedTime: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findDelayedArrivalTime(int arrivalTime, int delayedTime) {
        
    }
};
```
