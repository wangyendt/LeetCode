---
id: "2532"
slug: "time-to-cross-a-bridge"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","simulation","heap-priority-queue"]
ac_rate: 67.2363134856389
likes: 95
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/time-to-cross-a-bridge/"
leetcode_com_url: "https://leetcode.com/problems/time-to-cross-a-bridge/"
---

# 2532. 过桥的时间 / Time to Cross a Bridge

## 中文题目

共有 `k` 位工人计划将 `n` 个箱子从右侧的（旧）仓库移动到左侧的（新）仓库。给你两个整数 `n` 和 `k`，以及一个二维整数数组 `time` ，数组的大小为 `k x 4` ，其中 `time[i] = [righti, picki, lefti, puti]` 。

一条河将两座仓库分隔，只能通过一座桥通行。旧仓库位于河的右岸，新仓库在河的左岸。开始时，所有 `k` 位工人都在桥的左侧等待。为了移动这些箱子，第 `i` 位工人（下标从 **0** 开始）可以：

- 从左岸（新仓库）跨过桥到右岸（旧仓库），用时 `righti` 分钟。
- 从旧仓库选择一个箱子，并返回到桥边，用时 `picki` 分钟。不同工人可以同时搬起所选的箱子。
- 从右岸（旧仓库）跨过桥到左岸（新仓库），用时 `lefti` 分钟。
- 将箱子放入新仓库，并返回到桥边，用时 `puti` 分钟。不同工人可以同时放下所选的箱子。

如果满足下面任一条件，则认为工人 `i` 的 **效率低于** 工人 `j` ：

- `lefti + righti > leftj + rightj`
- `lefti + righti == leftj + rightj` 且 `i > j`

工人通过桥时需要遵循以下规则：

- 同时只能有一名工人过桥。
- 当桥梁未被使用时，优先让右侧 **效率最低** 的工人（已经拿起盒子的工人）过桥。如果不是，优先让左侧 **效率最低** 的工人通过。
- 如果左侧已经派出足够的工人来拾取所有剩余的箱子，则 **不会** 再从左侧派出工人。

请你返回最后一个箱子 **到达桥左侧** 的时间。

**示例 1：**

**输入：**n = 1, k = 3, time = \[\[1,1,2,1\],\[1,1,3,1\],\[1,1,4,1\]\]

**输出：**6

**解释：**

```
从 0 到 1 分钟：工人 2 通过桥到达右侧。
从 1 到 2 分钟：工人 2 从右侧仓库拿起箱子。
从 2 到 6 分钟：工人 2 通过桥到达左侧。
从 6 到 7 分钟：工人 2 向左侧仓库放下箱子。
整个过程在 7 分钟后结束。我们返回 6 因为该问题要求的是最后一名工人到达桥梁左侧的时间。
```

**示例 2：**

**输入：**n = 3, k = 2, time = \[\[1,5,1,8\],\[10,10,10,10\]\]

**输出：**37

**解释：**

```

```

最后一个盒子在37秒时到达左侧。请注意，我们并 **没有** 放下最后一个箱子，因为那样会花费更多时间，而且它们已经和工人们一起在左边。

**提示：**

- `1 <= n, k <= 104`
- `time.length == k`
- `time[i].length == 4`
- `1 <= lefti, picki, righti, puti <= 1000`

## English Statement

There are `k` workers who want to move `n` boxes from the right (old) warehouse to the left (new) warehouse. You are given the two integers `n` and `k`, and a 2D integer array `time` of size `k x 4` where `time[i] = [righti, picki, lefti, puti]`.

The warehouses are separated by a river and connected by a bridge. Initially, all `k` workers are waiting on the left side of the bridge. To move the boxes, the `ith` worker can do the following:

- Cross the bridge to the right side in `righti` minutes.
- Pick a box from the right warehouse in `picki` minutes.
- Cross the bridge to the left side in `lefti` minutes.
- Put the box into the left warehouse in `puti` minutes.

The `ith` worker is **less efficient** than the j`th` worker if either condition is met:

- `lefti + righti > leftj + rightj`
- `lefti + righti == leftj + rightj` and `i > j`

The following rules regulate the movement of the workers through the bridge:

- Only one worker can use the bridge at a time.
- When the bridge is unused prioritize the **least efficient** worker (who have picked up the box) on the right side to cross. If not, prioritize the **least efficient** worker on the left side to cross.
- If enough workers have already been dispatched from the left side to pick up all the remaining boxes, **no more** workers will be sent from the left side.

Return the **elapsed minutes** at which the last box reaches the **left side of the bridge**.

**Example 1:**

**Input:** n = 1, k = 3, time = \[\[1,1,2,1\],\[1,1,3,1\],\[1,1,4,1\]\]

**Output:** 6

**Explanation:**

```
From 0 to 1 minutes: worker 2 crosses the bridge to the right.
From 1 to 2 minutes: worker 2 picks up a box from the right warehouse.
From 2 to 6 minutes: worker 2 crosses the bridge to the left.
From 6 to 7 minutes: worker 2 puts a box at the left warehouse.
The whole process ends after 7 minutes. We return 6 because the problem asks for the instance of time at which the last worker reaches the left side of the bridge.
```

**Example 2:**

**Input:** n = 3, k = 2, time = \[\[1,5,1,8\],\[10,10,10,10\]\]

**Output:** 37

**Explanation:**

```

```

The last box reaches the left side at 37 seconds. Notice, how we **do not** put the last boxes down, as that would take more time, and they are already on the left with the workers.

**Constraints:**

- `1 <= n, k <= 104`
- `time.length == k`
- `time[i].length == 4`
- `1 <= lefti, picki, righti, puti <= 1000`

## Hints

- Try simulating this process.
- We can use a priority queue to query over the least efficient worker.

## Similar Questions

- [坐上公交的最晚时间](https://leetcode.cn/problems/the-latest-time-to-catch-a-bus/) (Medium)
- [雇佣 K 位工人的总代价](https://leetcode.cn/problems/total-cost-to-hire-k-workers/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findCrossingTime(self, n: int, k: int, time: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findCrossingTime(int n, int k, vector<vector<int>>& time) {
        
    }
};
```
