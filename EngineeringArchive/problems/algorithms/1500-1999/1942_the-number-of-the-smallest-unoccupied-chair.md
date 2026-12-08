---
id: "1942"
slug: "the-number-of-the-smallest-unoccupied-chair"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","heap-priority-queue"]
ac_rate: 48.034051359232436
likes: 68
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/the-number-of-the-smallest-unoccupied-chair/"
leetcode_com_url: "https://leetcode.com/problems/the-number-of-the-smallest-unoccupied-chair/"
---

# 1942. 最小未被占据椅子的编号 / The Number of the Smallest Unoccupied Chair

## 中文题目

有 `n` 个朋友在举办一个派对，这些朋友从 `0` 到 `n - 1` 编号。派对里有 **无数** 张椅子，编号为 `0` 到 `infinity` 。当一个朋友到达派对时，他会占据 **编号最小** 且未被占据的椅子。

- 比方说，当一个朋友到达时，如果椅子 `0` ，`1` 和 `5` 被占据了，那么他会占据 `2` 号椅子。

当一个朋友离开派对时，他的椅子会立刻变成未占据状态。如果同一时刻有另一个朋友到达，可以立即占据这张椅子。

给你一个下标从 **0** 开始的二维整数数组 `times` ，其中 `times[i] = [arrivali, leavingi]` 表示第 `i` 个朋友到达和离开的时刻，同时给你一个整数 `targetFriend` 。所有到达时间 **互不相同** 。

请你返回编号为 `targetFriend` 的朋友占据的 **椅子编号** 。

**示例 1：**

```
输入：times = [[1,4],[2,3],[4,6]], targetFriend = 1
输出：1
解释：
- 朋友 0 时刻 1 到达，占据椅子 0 。
- 朋友 1 时刻 2 到达，占据椅子 1 。
- 朋友 1 时刻 3 离开，椅子 1 变成未占据。
- 朋友 0 时刻 4 离开，椅子 0 变成未占据。
- 朋友 2 时刻 4 到达，占据椅子 0 。
朋友 1 占据椅子 1 ，所以返回 1 。
```

**示例 2：**

```
输入：times = [[3,10],[1,5],[2,6]], targetFriend = 0
输出：2
解释：
- 朋友 1 时刻 1 到达，占据椅子 0 。
- 朋友 2 时刻 2 到达，占据椅子 1 。
- 朋友 0 时刻 3 到达，占据椅子 2 。
- 朋友 1 时刻 5 离开，椅子 0 变成未占据。
- 朋友 2 时刻 6 离开，椅子 1 变成未占据。
- 朋友 0 时刻 10 离开，椅子 2 变成未占据。
朋友 0 占据椅子 2 ，所以返回 2 。
```

**提示：**

- `n == times.length`
- `2 <= n <= 104`
- `times[i].length == 2`
- `1 <= arrivali < leavingi <= 105`
- `0 <= targetFriend <= n - 1`
- 每个 `arrivali` 时刻 **互不相同** 。

## English Statement

There is a party where `n` friends numbered from `0` to `n - 1` are attending. There is an **infinite** number of chairs in this party that are numbered from `0` to `infinity`. When a friend arrives at the party, they sit on the unoccupied chair with the **smallest number**.

- For example, if chairs `0`, `1`, and `5` are occupied when a friend comes, they will sit on chair number `2`.

When a friend leaves the party, their chair becomes unoccupied at the moment they leave. If another friend arrives at that same moment, they can sit in that chair.

You are given a **0-indexed** 2D integer array `times` where `times[i] = [arrivali, leavingi]`, indicating the arrival and leaving times of the `ith` friend respectively, and an integer `targetFriend`. All arrival times are **distinct**.

Return *the **chair number** that the friend numbered* `targetFriend` *will sit on*.

**Example 1:**

```
Input: times = [[1,4],[2,3],[4,6]], targetFriend = 1
Output: 1
Explanation: 
- Friend 0 arrives at time 1 and sits on chair 0.
- Friend 1 arrives at time 2 and sits on chair 1.
- Friend 1 leaves at time 3 and chair 1 becomes empty.
- Friend 0 leaves at time 4 and chair 0 becomes empty.
- Friend 2 arrives at time 4 and sits on chair 0.
Since friend 1 sat on chair 1, we return 1.
```

**Example 2:**

```
Input: times = [[3,10],[1,5],[2,6]], targetFriend = 0
Output: 2
Explanation: 
- Friend 1 arrives at time 1 and sits on chair 0.
- Friend 2 arrives at time 2 and sits on chair 1.
- Friend 0 arrives at time 3 and sits on chair 2.
- Friend 1 leaves at time 5 and chair 0 becomes empty.
- Friend 2 leaves at time 6 and chair 1 becomes empty.
- Friend 0 leaves at time 10 and chair 2 becomes empty.
Since friend 0 sat on chair 2, we return 2.
```

**Constraints:**

- `n == times.length`
- `2 <= n <= 104`
- `times[i].length == 2`
- `1 <= arrivali < leavingi <= 105`
- `0 <= targetFriend <= n - 1`
- Each `arrivali` time is **distinct**.

## Hints

- Sort times by arrival time.
- for each arrival\_i find the smallest unoccupied chair and mark it as occupied until leaving\_i.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def smallestChair(self, times: List[List[int]], targetFriend: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int smallestChair(vector<vector<int>>& times, int targetFriend) {
        
    }
};
```
