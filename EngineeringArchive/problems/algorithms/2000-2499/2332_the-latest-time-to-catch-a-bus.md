---
id: "2332"
slug: "the-latest-time-to-catch-a-bus"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","binary-search","sorting"]
ac_rate: 31.63885920933673
likes: 99
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/the-latest-time-to-catch-a-bus/"
leetcode_com_url: "https://leetcode.com/problems/the-latest-time-to-catch-a-bus/"
---

# 2332. 坐上公交的最晚时间 / The Latest Time to Catch a Bus

## 中文题目

给你一个下标从 **0** 开始长度为 `n` 的整数数组 `buses` ，其中 `buses[i]` 表示第 `i` 辆公交车的出发时间。同时给你一个下标从 **0** 开始长度为 `m` 的整数数组 `passengers` ，其中 `passengers[j]` 表示第 `j` 位乘客的到达时间。所有公交车出发的时间互不相同，所有乘客到达的时间也互不相同。

给你一个整数 `capacity` ，表示每辆公交车 **最多** 能容纳的乘客数目。

每位乘客都会排队搭乘下一辆有座位的公交车。如果你在 `y` 时刻到达，公交在 `x` 时刻出发，满足 `y <= x` 且公交没有满，那么你可以搭乘这一辆公交。**最早** 到达的乘客优先上车。

返回你可以搭乘公交车的最晚到达公交站时间。你 **不能** 跟别的乘客同时刻到达。

**注意：**数组 `buses` 和 `passengers` 不一定是有序的。

**示例 1：**

```
输入：buses = [10,20], passengers = [2,17,18,19], capacity = 2
输出：16
解释：
第 1 辆公交车载着第 1 位乘客。
第 2 辆公交车载着你和第 2 位乘客。
注意你不能跟其他乘客同一时间到达，所以你必须在第二位乘客之前到达。
```

**示例 2：**

```
输入：buses = [20,30,10], passengers = [19,13,26,4,25,11,21], capacity = 2
输出：20
解释：
第 1 辆公交车载着第 4 位乘客。
第 2 辆公交车载着第 6 位和第 2 位乘客。
第 3 辆公交车载着第 1 位乘客和你。
```

**提示：**

- `n == buses.length`
- `m == passengers.length`
- `1 <= n, m, capacity <= 105`
- `2 <= buses[i], passengers[i] <= 109`
- `buses` 中的元素 **互不相同** 。
- `passengers` 中的元素 **互不相同** 。

## English Statement

You are given a **0-indexed** integer array `buses` of length `n`, where `buses[i]` represents the departure time of the `ith` bus. You are also given a **0-indexed** integer array `passengers` of length `m`, where `passengers[j]` represents the arrival time of the `jth` passenger. All bus departure times are unique. All passenger arrival times are unique.

You are given an integer `capacity`, which represents the **maximum** number of passengers that can get on each bus.

When a passenger arrives, they will wait in line for the next available bus. You can get on a bus that departs at `x` minutes if you arrive at `y` minutes where `y <= x`, and the bus is not full. Passengers with the **earliest** arrival times get on the bus first.

More formally when a bus arrives, either:

- If `capacity` or fewer passengers are waiting for a bus, they will **all** get on the bus, or
- The `capacity` passengers with the **earliest** arrival times will get on the bus.

Return *the latest time you may arrive at the bus station to catch a bus*. You **cannot** arrive at the same time as another passenger.

**Note:** The arrays `buses` and `passengers` are not necessarily sorted.

**Example 1:**

```
Input: buses = [10,20], passengers = [2,17,18,19], capacity = 2
Output: 16
Explanation: Suppose you arrive at time 16.
At time 10, the first bus departs with the 0th passenger. 
At time 20, the second bus departs with you and the 1st passenger.
Note that you may not arrive at the same time as another passenger, which is why you must arrive before the 1st passenger to catch the bus.
```

**Example 2:**

```
Input: buses = [20,30,10], passengers = [19,13,26,4,25,11,21], capacity = 2
Output: 20
Explanation: Suppose you arrive at time 20.
At time 10, the first bus departs with the 3rd passenger. 
At time 20, the second bus departs with the 5th and 1st passengers.
At time 30, the third bus departs with the 0th passenger and you.
Notice if you had arrived any later, then the 6th passenger would have taken your seat on the third bus.
```

**Constraints:**

- `n == buses.length`
- `m == passengers.length`
- `1 <= n, m, capacity <= 105`
- `2 <= buses[i], passengers[i] <= 109`
- Each element in `buses` is **unique**.
- Each element in `passengers` is **unique**.

## Hints

- Sort the buses and passengers arrays.
- Use 2 pointers to traverse buses and passengers with a simulation of passengers getting on a particular bus.

## Similar Questions

- [准时到达的列车最小时速](https://leetcode.cn/problems/minimum-speed-to-arrive-on-time/) (Medium)
- [运动员和训练师的最大匹配数](https://leetcode.cn/problems/maximum-matching-of-players-with-trainers/) (Medium)
- [通过门的时间](https://leetcode.cn/problems/time-taken-to-cross-the-door/) (Hard)
- [过桥的时间](https://leetcode.cn/problems/time-to-cross-a-bridge/) (Hard)
- [重排水果](https://leetcode.cn/problems/rearranging-fruits/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def latestTimeCatchTheBus(self, buses: List[int], passengers: List[int], capacity: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int latestTimeCatchTheBus(vector<int>& buses, vector<int>& passengers, int capacity) {
        
    }
};
```
