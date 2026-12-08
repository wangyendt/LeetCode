---
id: "1870"
slug: "minimum-speed-to-arrive-on-time"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search"]
ac_rate: 44.76480814907319
likes: 123
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-speed-to-arrive-on-time/"
leetcode_com_url: "https://leetcode.com/problems/minimum-speed-to-arrive-on-time/"
---

# 1870. 准时到达的列车最小时速 / Minimum Speed to Arrive on Time

## 中文题目

给你一个浮点数 `hour` ，表示你到达办公室可用的总通勤时间。要到达办公室，你必须按给定次序乘坐 `n` 趟列车。另给你一个长度为 `n` 的整数数组 `dist` ，其中 `dist[i]` 表示第 `i` 趟列车的行驶距离（单位是千米）。

每趟列车均只能在整点发车，所以你可能需要在两趟列车之间等待一段时间。

- 例如，第 `1` 趟列车需要 `1.5` 小时，那你必须再等待 `0.5` 小时，搭乘在第 2 小时发车的第 `2` 趟列车。

返回能满足你在时限前到达办公室所要求全部列车的 **最小正整数** 时速（单位：千米每小时），如果无法准时到达，则返回 `-1` 。

生成的测试用例保证答案不超过 `107` ，且 `hour` 的 **小数点后最多存在两位数字** 。

**示例 1：**

```
输入：dist = [1,3,2], hour = 6
输出：1
解释：速度为 1 时：
- 第 1 趟列车运行需要 1/1 = 1 小时。
- 由于是在整数时间到达，可以立即换乘在第 1 小时发车的列车。第 2 趟列车运行需要 3/1 = 3 小时。
- 由于是在整数时间到达，可以立即换乘在第 4 小时发车的列车。第 3 趟列车运行需要 2/1 = 2 小时。
- 你将会恰好在第 6 小时到达。
```

**示例 2：**

```
输入：dist = [1,3,2], hour = 2.7
输出：3
解释：速度为 3 时：
- 第 1 趟列车运行需要 1/3 = 0.33333 小时。
- 由于不是在整数时间到达，故需要等待至第 1 小时才能搭乘列车。第 2 趟列车运行需要 3/3 = 1 小时。
- 由于是在整数时间到达，可以立即换乘在第 2 小时发车的列车。第 3 趟列车运行需要 2/3 = 0.66667 小时。
- 你将会在第 2.66667 小时到达。
```

**示例 3：**

```
输入：dist = [1,3,2], hour = 1.9
输出：-1
解释：不可能准时到达，因为第 3 趟列车最早是在第 2 小时发车。
```

**提示：**

- `n == dist.length`
- `1 <= n <= 105`
- `1 <= dist[i] <= 105`
- `1 <= hour <= 109`
- `hours` 中，小数点后最多存在两位数字

## English Statement

You are given a floating-point number `hour`, representing the amount of time you have to reach the office. To commute to the office, you must take `n` trains in sequential order. You are also given an integer array `dist` of length `n`, where `dist[i]` describes the distance (in kilometers) of the `ith` train ride.

Each train can only depart at an integer hour, so you may need to wait in between each train ride.

- For example, if the `1st` train ride takes `1.5` hours, you must wait for an additional `0.5` hours before you can depart on the `2nd` train ride at the 2 hour mark.

Return *the **minimum positive integer** speed **(in kilometers per hour)** that all the trains must travel at for you to reach the office on time, or* `-1` *if it is impossible to be on time*.

Tests are generated such that the answer will not exceed `107` and `hour` will have **at most two digits after the decimal point**.

**Example 1:**

```
Input: dist = [1,3,2], hour = 6
Output: 1
Explanation: At speed 1:
- The first train ride takes 1/1 = 1 hour.
- Since we are already at an integer hour, we depart immediately at the 1 hour mark. The second train takes 3/1 = 3 hours.
- Since we are already at an integer hour, we depart immediately at the 4 hour mark. The third train takes 2/1 = 2 hours.
- You will arrive at exactly the 6 hour mark.
```

**Example 2:**

```
Input: dist = [1,3,2], hour = 2.7
Output: 3
Explanation: At speed 3:
- The first train ride takes 1/3 = 0.33333 hours.
- Since we are not at an integer hour, we wait until the 1 hour mark to depart. The second train ride takes 3/3 = 1 hour.
- Since we are already at an integer hour, we depart immediately at the 2 hour mark. The third train takes 2/3 = 0.66667 hours.
- You will arrive at the 2.66667 hour mark.
```

**Example 3:**

```
Input: dist = [1,3,2], hour = 1.9
Output: -1
Explanation: It is impossible because the earliest the third train can depart is at the 2 hour mark.
```

**Constraints:**

- `n == dist.length`
- `1 <= n <= 105`
- `1 <= dist[i] <= 105`
- `1 <= hour <= 109`
- There will be at most two digits after the decimal point in `hour`.

## Hints

- Given the speed the trains are traveling at, can you find the total time it takes for you to arrive?
- Is there a cutoff where any speeds larger will always allow you to arrive on time?

## Similar Questions

- [每个小孩最多能分到多少糖果](https://leetcode.cn/problems/maximum-candies-allocated-to-k-children/) (Medium)
- [准时抵达会议现场的最小跳过休息次数](https://leetcode.cn/problems/minimum-skips-to-arrive-at-meeting-on-time/) (Hard)
- [完成旅途的最少时间](https://leetcode.cn/problems/minimum-time-to-complete-trips/) (Medium)
- [坐上公交的最晚时间](https://leetcode.cn/problems/the-latest-time-to-catch-a-bus/) (Medium)
- [最小化数组中的最大值](https://leetcode.cn/problems/minimize-maximum-of-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minSpeedOnTime(self, dist: list[int], hour: float) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSpeedOnTime(vector<int>& dist, double hour) {
        
    }
};
```
