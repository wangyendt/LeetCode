---
id: "3027"
slug: "find-the-number-of-ways-to-place-people-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["geometry","array","math","enumeration","sorting"]
ac_rate: 64.04472264871461
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-number-of-ways-to-place-people-ii/"
leetcode_com_url: "https://leetcode.com/problems/find-the-number-of-ways-to-place-people-ii/"
---

# 3027. 人员站位的方案数 II / Find the Number of Ways to Place People II

## 中文题目

给你一个 `n x 2` 的二维数组 `points` ，它表示二维平面上的一些点坐标，其中 `points[i] = [xi, yi]` 。

我们定义 x 轴的正方向为 **右** （**x 轴递增的方向**），x 轴的负方向为 **左** （**x 轴递减的方向**）。类似的，我们定义 y 轴的正方向为 **上** （**y 轴递增的方向**），y 轴的负方向为 **下** （**y 轴递减的方向**）。

你需要安排这 `n` 个人的站位，这 `n` 个人中包括 Alice 和 Bob 。你需要确保每个点处 **恰好** 有 **一个** 人。同时，Alice 想跟 Bob 单独玩耍，所以 Alice 会以 Alice 的坐标为 **左上角** ，Bob 的坐标为 **右下角** 建立一个矩形的围栏（**注意**，围栏可能 **不** 包含任何区域，也就是说围栏可能是一条线段）。如果围栏的 **内部** 或者 **边缘** 上有任何其他人，Alice 都会难过。

请你在确保 Alice **不会** 难过的前提下，返回 Alice 和 Bob 可以选择的 **点对** 数目。

**注意**，Alice 建立的围栏必须确保 Alice 的位置是矩形的左上角，Bob 的位置是矩形的右下角。比方说，以 `(1, 1)` ，`(1, 3)` ，`(3, 1)` 和 `(3, 3)` 为矩形的四个角，给定下图的两个输入，Alice 都不能建立围栏，原因如下：

- 图一中，Alice 在 `(3, 3)` 且 Bob 在 `(1, 1)` ，Alice 的位置不是左上角且 Bob 的位置不是右下角。
- 图二中，Alice 在 `(1, 3)` 且 Bob 在 `(1, 1)`（如图所示，用矩形代替线条），Bob 的位置不是在围栏的右下角。

![](https://assets.leetcode.com/uploads/2024/01/04/example0alicebob-1.png)

**示例 1：**

![](https://assets.leetcode.com/uploads/2024/01/04/example1alicebob.png)

```
输入：points = [[1,1],[2,2],[3,3]]
输出：0
解释：没有办法可以让 Alice 的围栏以 Alice 的位置为左上角且 Bob 的位置为右下角。所以我们返回 0 。
```

**示例 2：**

**[![](https://pic.leetcode.cn/1708226715-CxjXKb-20240218-112338.jpeg)](https://pic.leetcode.cn/1708226715-CxjXKb-20240218-112338.jpeg)**

```
输入：points = [[6,2],[4,4],[2,6]]
输出：2
解释：总共有 2 种方案安排 Alice 和 Bob 的位置，使得 Alice 不会难过：
- Alice 站在 (4, 4) ，Bob 站在 (6, 2) 。
- Alice 站在 (2, 6) ，Bob 站在 (4, 4) 。
不能安排 Alice 站在 (2, 6) 且 Bob 站在 (6, 2) ，因为站在 (4, 4) 的人处于围栏内。
```

**示例 3：**

**[![](https://pic.leetcode.cn/1708226721-wTbEuK-20240218-112351.jpeg)](https://pic.leetcode.cn/1708226721-wTbEuK-20240218-112351.jpeg)**

```
输入：points = [[3,1],[1,3],[1,1]]
输出：2
解释：总共有 2 种方案安排 Alice 和 Bob 的位置，使得 Alice 不会难过：
- Alice 站在 (1, 1) ，Bob 站在 (3, 1) 。
- Alice 站在 (1, 3) ，Bob 站在 (1, 1) 。
不能安排 Alice 站在 (1, 3) 且 Bob 站在 (3, 1) ，因为站在 (1, 1) 的人处于围栏内。
注意围栏是可以不包含任何面积的，上图中第一和第二个围栏都是合法的。
```

**提示：**

- `2 <= n <= 1000`
- `points[i].length == 2`
- `-109 <= points[i][0], points[i][1] <= 109`
- `points[i]` 点对两两不同。

## English Statement

You are given a 2D array `points` of size `n x 2` representing integer coordinates of some points on a 2D-plane, where `points[i] = [xi, yi]`.

We define the **right** direction as positive x-axis (**increasing x-coordinate**) and the **left** direction as negative x-axis (**decreasing x-coordinate**). Similarly, we define the **up** direction as positive y-axis (**increasing y-coordinate**) and the **down** direction as negative y-axis (**decreasing y-coordinate**)

You have to place `n` people, including Alice and Bob, at these points such that there is **exactly one** person at every point. Alice wants to be alone with Bob, so Alice will build a rectangular fence with Alice's position as the **upper left corner** and Bob's position as the **lower right corner** of the fence (**Note** that the fence **might not** enclose any area, i.e. it can be a line). If any person other than Alice and Bob is either **inside** the fence or **on** the fence, Alice will be sad.

Return *the number of **pairs of points** where you can place Alice and Bob, such that Alice **does not** become sad on building the fence*.

**Note** that Alice can only build a fence with Alice's position as the upper left corner, and Bob's position as the lower right corner. For example, Alice cannot build either of the fences in the picture below with four corners `(1, 1)`, `(1, 3)`, `(3, 1)`, and `(3, 3)`, because:

- With Alice at `(3, 3)` and Bob at `(1, 1)`, Alice's position is not the upper left corner and Bob's position is not the lower right corner of the fence.
- With Alice at `(1, 3)` and Bob at `(1, 1)` (as the rectangle shown in the image instead of a line), Bob's position is not the lower right corner of the fence.

![](https://assets.leetcode.com/uploads/2024/01/04/example0alicebob-1.png)

**Example 1:**

![](https://assets.leetcode.com/uploads/2024/01/04/example1alicebob.png)

```
Input: points = [[1,1],[2,2],[3,3]]
Output: 0
Explanation: There is no way to place Alice and Bob such that Alice can build a fence with Alice's position as the upper left corner and Bob's position as the lower right corner. Hence we return 0. 
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2024/02/04/example2alicebob.png)

```
Input: points = [[6,2],[4,4],[2,6]]
Output: 2
Explanation: There are two ways to place Alice and Bob such that Alice will not be sad:
- Place Alice at (4, 4) and Bob at (6, 2).
- Place Alice at (2, 6) and Bob at (4, 4).
You cannot place Alice at (2, 6) and Bob at (6, 2) because the person at (4, 4) will be inside the fence.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2024/02/04/example4alicebob.png)

```
Input: points = [[3,1],[1,3],[1,1]]
Output: 2
Explanation: There are two ways to place Alice and Bob such that Alice will not be sad:
- Place Alice at (1, 1) and Bob at (3, 1).
- Place Alice at (1, 3) and Bob at (1, 1).
You cannot place Alice at (1, 3) and Bob at (3, 1) because the person at (1, 1) will be on the fence.
Note that it does not matter if the fence encloses any area, the first and second fences in the image are valid.
```

**Constraints:**

- `2 <= n <= 1000`
- `points[i].length == 2`
- `-109 <= points[i][0], points[i][1] <= 109`
- All `points[i]` are distinct.

## Hints

- Sort the points by x-coordinate in non-decreasing order and break the tie by sorting the y-coordinate in non-increasing order.
- Now consider two points upper-left corner `points[i]` and lower-right corner `points[j]`, such that `i < j` and `points[i][0] <= points[j][0]` and `points[i][1] >= points[j][1]`.
- Instead of brute force looping, we can save the largest y-coordinate that is no larger than `points[i][1]` when looping on `j`, say the value is `m`. And if `m < points[j][1]`, the upper-left and lower-right corner pair is valid.
- The actual values don’t matter, we can compress all x-coordinates and y-coordinates to the range `[1, n]`. Can we use prefix sum now?

## Similar Questions

- [矩形面积](https://leetcode.cn/problems/rectangle-area/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numberOfPairs(self, points: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfPairs(vector<vector<int>>& points) {
        
    }
};
```
