---
id: "2187"
slug: "minimum-time-to-complete-trips"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search"]
ac_rate: 40.3146683455974
likes: 171
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-time-to-complete-trips/"
leetcode_com_url: "https://leetcode.com/problems/minimum-time-to-complete-trips/"
---

# 2187. 完成旅途的最少时间 / Minimum Time to Complete Trips

## 中文题目

给你一个数组 `time` ，其中 `time[i]` 表示第 `i` 辆公交车完成 **一趟****旅途** 所需要花费的时间。

每辆公交车可以 **连续** 完成多趟旅途，也就是说，一辆公交车当前旅途完成后，可以 **立马开始** 下一趟旅途。每辆公交车 **独立** 运行，也就是说可以同时有多辆公交车在运行且互不影响。

给你一个整数 `totalTrips` ，表示所有公交车 **总共** 需要完成的旅途数目。请你返回完成 **至少** `totalTrips` 趟旅途需要花费的 **最少** 时间。

**示例 1：**

```
输入：time = [1,2,3], totalTrips = 5
输出：3
解释：
- 时刻 t = 1 ，每辆公交车完成的旅途数分别为 [1,0,0] 。
  已完成的总旅途数为 1 + 0 + 0 = 1 。
- 时刻 t = 2 ，每辆公交车完成的旅途数分别为 [2,1,0] 。
  已完成的总旅途数为 2 + 1 + 0 = 3 。
- 时刻 t = 3 ，每辆公交车完成的旅途数分别为 [3,1,1] 。
  已完成的总旅途数为 3 + 1 + 1 = 5 。
所以总共完成至少 5 趟旅途的最少时间为 3 。
```

**示例 2：**

```
输入：time = [2], totalTrips = 1
输出：2
解释：
只有一辆公交车，它将在时刻 t = 2 完成第一趟旅途。
所以完成 1 趟旅途的最少时间为 2 。
```

**提示：**

- `1 <= time.length <= 105`
- `1 <= time[i], totalTrips <= 107`

## English Statement

You are given an array `time` where `time[i]` denotes the time taken by the `ith` bus to complete **one trip**.

Each bus can make multiple trips **successively**; that is, the next trip can start **immediately after** completing the current trip. Also, each bus operates **independently**; that is, the trips of one bus do not influence the trips of any other bus.

You are also given an integer `totalTrips`, which denotes the number of trips all buses should make **in total**. Return *the **minimum time** required for all buses to complete **at least*** `totalTrips` *trips*.

**Example 1:**

```
Input: time = [1,2,3], totalTrips = 5
Output: 3
Explanation:
- At time t = 1, the number of trips completed by each bus are [1,0,0]. 
  The total number of trips completed is 1 + 0 + 0 = 1.
- At time t = 2, the number of trips completed by each bus are [2,1,0]. 
  The total number of trips completed is 2 + 1 + 0 = 3.
- At time t = 3, the number of trips completed by each bus are [3,1,1]. 
  The total number of trips completed is 3 + 1 + 1 = 5.
So the minimum time needed for all buses to complete at least 5 trips is 3.
```

**Example 2:**

```
Input: time = [2], totalTrips = 1
Output: 2
Explanation:
There is only one bus, and it will complete its first trip at t = 2.
So the minimum time needed to complete 1 trip is 2.
```

**Constraints:**

- `1 <= time.length <= 105`
- `1 <= time[i], totalTrips <= 107`

## Hints

- For a given amount of time, how can we count the total number of trips completed by all buses within that time?
- Consider using binary search.

## Similar Questions

- [每个小孩最多能分到多少糖果](https://leetcode.cn/problems/maximum-candies-allocated-to-k-children/) (Medium)
- [准时到达的列车最小时速](https://leetcode.cn/problems/minimum-speed-to-arrive-on-time/) (Medium)
- [分配给商店的最多商品的最小值](https://leetcode.cn/problems/minimized-maximum-of-products-distributed-to-any-store/) (Medium)
- [同时运行 N 台电脑的最长时间](https://leetcode.cn/problems/maximum-running-time-of-n-computers/) (Hard)
- [预算内的最多机器人数目](https://leetcode.cn/problems/maximum-number-of-robots-within-budget/) (Hard)
- [最小化数组中的最大值](https://leetcode.cn/problems/minimize-maximum-of-array/) (Medium)
- [对 Bob 造成的最少伤害](https://leetcode.cn/problems/minimum-amount-of-damage-dealt-to-bob/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minimumTime(vector<int>& time, int totalTrips) {
        
    }
};
```
