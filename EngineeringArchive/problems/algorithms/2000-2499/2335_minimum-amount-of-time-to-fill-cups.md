---
id: "2335"
slug: "minimum-amount-of-time-to-fill-cups"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","array","sorting","heap-priority-queue"]
ac_rate: 64.96000774043733
likes: 134
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-amount-of-time-to-fill-cups/"
leetcode_com_url: "https://leetcode.com/problems/minimum-amount-of-time-to-fill-cups/"
---

# 2335. 装满杯子需要的最短总时长 / Minimum Amount of Time to Fill Cups

## 中文题目

现有一台饮水机，可以制备冷水、温水和热水。每秒钟，可以装满 `2` 杯 **不同** 类型的水或者 `1` 杯任意类型的水。

给你一个下标从 **0** 开始、长度为 `3` 的整数数组 `amount` ，其中 `amount[0]`、`amount[1]` 和 `amount[2]` 分别表示需要装满冷水、温水和热水的杯子数量。返回装满所有杯子所需的 **最少** 秒数。

**示例 1：**

```
输入：amount = [1,4,2]
输出：4
解释：下面给出一种方案：
第 1 秒：装满一杯冷水和一杯温水。
第 2 秒：装满一杯温水和一杯热水。
第 3 秒：装满一杯温水和一杯热水。
第 4 秒：装满一杯温水。
可以证明最少需要 4 秒才能装满所有杯子。
```

**示例 2：**

```
输入：amount = [5,4,4]
输出：7
解释：下面给出一种方案：
第 1 秒：装满一杯冷水和一杯热水。
第 2 秒：装满一杯冷水和一杯温水。
第 3 秒：装满一杯冷水和一杯温水。
第 4 秒：装满一杯温水和一杯热水。
第 5 秒：装满一杯冷水和一杯热水。
第 6 秒：装满一杯冷水和一杯温水。
第 7 秒：装满一杯热水。
```

**示例 3：**

```
输入：amount = [5,0,0]
输出：5
解释：每秒装满一杯冷水。
```

**提示：**

- `amount.length == 3`
- `0 <= amount[i] <= 100`

## English Statement

You have a water dispenser that can dispense cold, warm, and hot water. Every second, you can either fill up `2` cups with **different** types of water, or `1` cup of any type of water.

You are given a **0-indexed** integer array `amount` of length `3` where `amount[0]`, `amount[1]`, and `amount[2]` denote the number of cold, warm, and hot water cups you need to fill respectively. Return *the **minimum** number of seconds needed to fill up all the cups*.

**Example 1:**

```
Input: amount = [1,4,2]
Output: 4
Explanation: One way to fill up the cups is:
Second 1: Fill up a cold cup and a warm cup.
Second 2: Fill up a warm cup and a hot cup.
Second 3: Fill up a warm cup and a hot cup.
Second 4: Fill up a warm cup.
It can be proven that 4 is the minimum number of seconds needed.
```

**Example 2:**

```
Input: amount = [5,4,4]
Output: 7
Explanation: One way to fill up the cups is:
Second 1: Fill up a cold cup, and a hot cup.
Second 2: Fill up a cold cup, and a warm cup.
Second 3: Fill up a cold cup, and a warm cup.
Second 4: Fill up a warm cup, and a hot cup.
Second 5: Fill up a cold cup, and a hot cup.
Second 6: Fill up a cold cup, and a warm cup.
Second 7: Fill up a hot cup.
```

**Example 3:**

```
Input: amount = [5,0,0]
Output: 5
Explanation: Every second, we fill up a cold cup.
```

**Constraints:**

- `amount.length == 3`
- `0 <= amount[i] <= 100`

## Hints

- To minimize the amount of time needed, you want to fill up as many cups as possible in each second. This means that you want to maximize the number of seconds where you are filling up two cups.
- You always want to fill up the two types of water with the most unfilled cups.

## Similar Questions

- [多次求和构造目标数组](https://leetcode.cn/problems/construct-target-array-with-multiple-sums/) (Hard)
- [移除石子的最大得分](https://leetcode.cn/problems/maximum-score-from-removing-stones/) (Medium)
- [同时运行 N 台电脑的最长时间](https://leetcode.cn/problems/maximum-running-time-of-n-computers/) (Hard)
- [使数组相等的最小开销](https://leetcode.cn/problems/minimum-cost-to-make-array-equal/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def fillCups(self, amount: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int fillCups(vector<int>& amount) {
        
    }
};
```
