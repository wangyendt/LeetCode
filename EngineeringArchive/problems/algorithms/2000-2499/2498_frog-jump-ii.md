---
id: "2498"
slug: "frog-jump-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","binary-search"]
ac_rate: 65.09840098400984
likes: 41
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/frog-jump-ii/"
leetcode_com_url: "https://leetcode.com/problems/frog-jump-ii/"
---

# 2498. 青蛙过河 II / Frog Jump II

## 中文题目

给你一个下标从 **0** 开始的整数数组 `stones` ，数组中的元素 **严格递增** ，表示一条河中石头的位置。

一只青蛙一开始在第一块石头上，它想到达最后一块石头，然后回到第一块石头。同时每块石头 **至多** 到达 **一次。**

一次跳跃的 **长度** 是青蛙跳跃前和跳跃后所在两块石头之间的距离。

- 更正式的，如果青蛙从 `stones[i]` 跳到 `stones[j]` ，跳跃的长度为 `|stones[i] - stones[j]|` 。

一条路径的 **代价** 是这条路径里的 **最大跳跃长度** 。

请你返回这只青蛙的 **最小代价** 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2026/02/23/2498_ex0.png)

```
输入：stones = [0,2,5,6,7]
输出：5
解释：上图展示了一条最优路径。
这条路径的代价是 5 ，是这条路径中的最大跳跃长度。
无法得到一条代价小于 5 的路径，我们返回 5 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2026/02/23/2498_ex1.png)

```
输入：stones = [0,3,9]
输出：9
解释：
青蛙可以直接跳到最后一块石头，然后跳回第一块石头。
在这条路径中，每次跳跃长度都是 9 。所以路径代价是 max(9, 9) = 9 。
这是可行路径中的最小代价。
```

**提示：**

- `2 <= stones.length <= 105`
- `0 <= stones[i] <= 109`
- `stones[0] == 0`
- `stones` 中的元素严格递增。

## English Statement

You are given a **0-indexed** integer array `stones` sorted in **strictly increasing order** representing the positions of stones in a river.

A frog, initially on the first stone, wants to travel to the last stone and then return to the first stone. However, it can jump to any stone **at most once**.

The **length** of a jump is the absolute difference between the position of the stone the frog is currently on and the position of the stone to which the frog jumps.

- More formally, if the frog is at `stones[i]` and is jumping to `stones[j]`, the length of the jump is `|stones[i] - stones[j]|`.

The **cost** of a path is the **maximum length of a jump** among all jumps in the path.

Return *the **minimum** cost of a path for the frog*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2026/02/23/2498_ex0.png)

```
Input: stones = [0,2,5,6,7]
Output: 5
Explanation: The above figure represents one of the optimal paths the frog can take.
The cost of this path is 5, which is the maximum length of a jump.
Since it is not possible to achieve a cost of less than 5, we return it.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2026/02/23/2498_ex1.png)

```
Input: stones = [0,3,9]
Output: 9
Explanation: 
The frog can jump directly to the last stone and come back to the first stone. 
In this case, the length of each jump will be 9. The cost for the path will be max(9, 9) = 9.
It can be shown that this is the minimum achievable cost.
```

**Constraints:**

- `2 <= stones.length <= 105`
- `0 <= stones[i] <= 109`
- `stones[0] == 0`
- `stones` is sorted in a strictly increasing order.

## Hints

- One of the optimal strategies will be to jump to every stone.
- Skipping just one stone in every forward jump and jumping to those skipped stones in backward jump can minimize the maximum jump.

## Similar Questions

- [爬楼梯](https://leetcode.cn/problems/climbing-stairs/) (Easy)
- [爱吃香蕉的珂珂](https://leetcode.cn/problems/koko-eating-bananas/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxJump(self, stones: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxJump(vector<int>& stones) {
        
    }
};
```
