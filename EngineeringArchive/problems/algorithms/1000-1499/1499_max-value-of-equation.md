---
id: "1499"
slug: "max-value-of-equation"
difficulty: "Hard"
category: "Algorithms"
tags: ["queue","array","sliding-window","monotonic-queue","heap-priority-queue"]
ac_rate: 49.14401906552682
likes: 197
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/max-value-of-equation/"
leetcode_com_url: "https://leetcode.com/problems/max-value-of-equation/"
---

# 1499. 满足不等式的最大值 / Max Value of Equation

## 中文题目

给你一个数组 `points` 和一个整数 `k` 。数组中每个元素都表示二维平面上的点的坐标，并按照横坐标 x 的值从小到大排序。也就是说 `points[i] = [xi, yi]` ，并且在 `1 <= i < j <= points.length` 的前提下， `xi < xj` 总成立。

请你找出 `yi + yj + |xi - xj|` 的 **最大值**，其中 `|xi - xj| <= k` 且 `1 <= i < j <= points.length`。

题目测试数据保证至少存在一对能够满足 `|xi - xj| <= k` 的点。

**示例 1：**

```
输入：points = [[1,3],[2,0],[5,10],[6,-10]], k = 1
输出：4
解释：前两个点满足 |xi - xj| <= 1 ，代入方程计算，则得到值 3 + 0 + |1 - 2| = 4 。第三个和第四个点也满足条件，得到值 10 + -10 + |5 - 6| = 1 。
没有其他满足条件的点，所以返回 4 和 1 中最大的那个。
```

**示例 2：**

```
输入：points = [[0,0],[3,0],[9,2]], k = 3
输出：3
解释：只有前两个点满足 |xi - xj| <= 3 ，代入方程后得到值 0 + 0 + |0 - 3| = 3 。
```

**提示：**

- `2 <= points.length <= 105`
- `points[i].length == 2`
- `-108 <= xi, yi <= 108`
- `0 <= k <= 2 * 108`
- 对于所有的 `1 <= i < j <= points.length`，均有 `xi < xj`。
- `xi` 构成一个严格递增序列。

## English Statement

You are given an array `points` containing the coordinates of points on a 2D plane, sorted by the x-values, where `points[i] = [xi, yi]` such that `xi < xj` for all `1 <= i < j <= points.length`. You are also given an integer `k`.

Return *the maximum value of the equation* `yi + yj + |xi - xj|` where `|xi - xj| <= k` and `1 <= i < j <= points.length`.

It is guaranteed that there exists at least one pair of points that satisfy the constraint `|xi - xj| <= k`.

**Example 1:**

```
Input: points = [[1,3],[2,0],[5,10],[6,-10]], k = 1
Output: 4
Explanation: The first two points satisfy the condition |xi - xj| <= 1 and if we calculate the equation we get 3 + 0 + |1 - 2| = 4. Third and fourth points also satisfy the condition and give a value of 10 + -10 + |5 - 6| = 1.
No other pairs satisfy the condition, so we return the max of 4 and 1.
```

**Example 2:**

```
Input: points = [[0,0],[3,0],[9,2]], k = 3
Output: 3
Explanation: Only the first two points have an absolute difference of 3 or less in the x-values, and give the value of 0 + 0 + |0 - 3| = 3.
```

**Constraints:**

- `2 <= points.length <= 105`
- `points[i].length == 2`
- `-108 <= xi, yi <= 108`
- `0 <= k <= 2 * 108`
- `xi < xj` for all `1 <= i < j <= points.length`
- `xi` form a strictly increasing sequence.

## Hints

- Use a priority queue to store for each point i, the tuple \[yi-xi, xi\]
- Loop through the array and pop elements from the heap if the condition xj - xi > k, where j is the current index and i is the point on top the queue.
- After popping elements from the queue. If the queue is not empty, calculate the equation with the current point and the point on top of the queue and maximize the answer.

## Similar Questions

- [统计数对](https://leetcode.cn/problems/count-pairs-in-two-arrays/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findMaxValueOfEquation(self, points: list[list[int]], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findMaxValueOfEquation(vector<vector<int>>& points, int k) {
        
    }
};
```
