---
id: "2106"
slug: "maximum-fruits-harvested-after-at-most-k-steps"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","binary-search","prefix-sum","sliding-window"]
ac_rate: 49.146381926220855
likes: 209
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-fruits-harvested-after-at-most-k-steps/"
leetcode_com_url: "https://leetcode.com/problems/maximum-fruits-harvested-after-at-most-k-steps/"
---

# 2106. 摘水果 / Maximum Fruits Harvested After at Most K Steps

## 中文题目

在一个无限的 x 坐标轴上，有许多水果分布在其中某些位置。给你一个二维整数数组 `fruits` ，其中 `fruits[i] = [positioni, amounti]` 表示共有 `amounti` 个水果放置在 `positioni` 上。`fruits` 已经按 `positioni` **升序排列** ，每个 `positioni` **互不相同** 。

另给你两个整数 `startPos` 和 `k` 。最初，你位于 `startPos` 。从任何位置，你可以选择 **向左或者向右** 走。在 x 轴上每移动 **一个单位** ，就记作 **一步** 。你总共可以走 **最多** `k` 步。你每达到一个位置，都会摘掉全部的水果，水果也将从该位置消失（不会再生）。

返回你可以摘到水果的 **最大总数** 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/11/21/1.png)

```
输入：fruits = [[2,8],[6,3],[8,6]], startPos = 5, k = 4
输出：9
解释：
最佳路线为：
- 向右移动到位置 6 ，摘到 3 个水果
- 向右移动到位置 8 ，摘到 6 个水果
移动 3 步，共摘到 3 + 6 = 9 个水果
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/11/21/2.png)

```
输入：fruits = [[0,9],[4,1],[5,7],[6,2],[7,4],[10,9]], startPos = 5, k = 4
输出：14
解释：
可以移动最多 k = 4 步，所以无法到达位置 0 和位置 10 。
最佳路线为：
- 在初始位置 5 ，摘到 7 个水果
- 向左移动到位置 4 ，摘到 1 个水果
- 向右移动到位置 6 ，摘到 2 个水果
- 向右移动到位置 7 ，摘到 4 个水果
移动 1 + 3 = 4 步，共摘到 7 + 1 + 2 + 4 = 14 个水果
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2021/11/21/3.png)

```
输入：fruits = [[0,3],[6,4],[8,5]], startPos = 3, k = 2
输出：0
解释：
最多可以移动 k = 2 步，无法到达任一有水果的地方
```

**提示：**

- `1 <= fruits.length <= 105`
- `fruits[i].length == 2`
- `0 <= startPos, positioni <= 2 * 105`
- 对于任意 `i > 0` ，`positioni-1 < positioni` 均成立（下标从 **0** 开始计数）
- `1 <= amounti <= 104`
- `0 <= k <= 2 * 105`

## English Statement

Fruits are available at some positions on an infinite x-axis. You are given a 2D integer array `fruits` where `fruits[i] = [positioni, amounti]` depicts `amounti` fruits at the position `positioni`. `fruits` is already **sorted** by `positioni` in **ascending order**, and each `positioni` is **unique**.

You are also given an integer `startPos` and an integer `k`. Initially, you are at the position `startPos`. From any position, you can either walk to the **left or right**. It takes **one step** to move **one unit** on the x-axis, and you can walk **at most** `k` steps in total. For every position you reach, you harvest all the fruits at that position, and the fruits will disappear from that position.

Return *the **maximum total number** of fruits you can harvest*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/11/21/1.png)

```
Input: fruits = [[2,8],[6,3],[8,6]], startPos = 5, k = 4
Output: 9
Explanation: 
The optimal way is to:
- Move right to position 6 and harvest 3 fruits
- Move right to position 8 and harvest 6 fruits
You moved 3 steps and harvested 3 + 6 = 9 fruits in total.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/11/21/2.png)

```
Input: fruits = [[0,9],[4,1],[5,7],[6,2],[7,4],[10,9]], startPos = 5, k = 4
Output: 14
Explanation: 
You can move at most k = 4 steps, so you cannot reach position 0 nor 10.
The optimal way is to:
- Harvest the 7 fruits at the starting position 5
- Move left to position 4 and harvest 1 fruit
- Move right to position 6 and harvest 2 fruits
- Move right to position 7 and harvest 4 fruits
You moved 1 + 3 = 4 steps and harvested 7 + 1 + 2 + 4 = 14 fruits in total.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/11/21/3.png)

```
Input: fruits = [[0,3],[6,4],[8,5]], startPos = 3, k = 2
Output: 0
Explanation:
You can move at most k = 2 steps and cannot reach any position with fruits.
```

**Constraints:**

- `1 <= fruits.length <= 105`
- `fruits[i].length == 2`
- `0 <= startPos, positioni <= 2 * 105`
- `positioni-1 < positioni` for any `i > 0` (**0-indexed**)
- `1 <= amounti <= 104`
- `0 <= k <= 2 * 105`

## Hints

- Does an optimal path have very few patterns? For example, could a path that goes left, turns and goes right, then turns again and goes left be any better than a path that simply goes left, turns, and goes right?
- The optimal path turns at most once. That is, the optimal path is one of these: to go left only; to go right only; to go left, turn and go right; or to go right, turn and go left.
- Moving x steps left then k-x steps right gives you a range of positions that you can reach.
- Use prefix sums to get the sum of all fruits for each possible range.
- Use a similar strategy for all the paths that go right, then turn and go left.

## Similar Questions

- [最大的团队表现值](https://leetcode.cn/problems/maximum-performance-of-a-team/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maxTotalFruits(self, fruits: List[List[int]], startPos: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxTotalFruits(vector<vector<int>>& fruits, int startPos, int k) {
        
    }
};
```
