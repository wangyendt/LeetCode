---
id: "587"
slug: "erect-the-fence"
difficulty: "Hard"
category: "Algorithms"
tags: ["geometry","array","math","convex-hull","polygons"]
ac_rate: 60.00874253242022
likes: 243
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/erect-the-fence/"
leetcode_com_url: "https://leetcode.com/problems/erect-the-fence/"
---

# 587. 安装栅栏 / Erect the Fence

## 中文题目

给定一个数组 `trees`，其中 `trees[i] = [xi, yi]` 表示树在花园中的位置。

你被要求用最短长度的绳子把整个花园围起来，因为绳子很贵。只有把 **所有的树都围起来**，花园才围得很好。

返回*恰好位于围栏周边的树木的坐标*。

**示例 1:**

![](https://assets.leetcode.com/uploads/2021/04/24/erect2-plane.jpg)

```
输入: points = [[1,1],[2,2],[2,0],[2,4],[3,3],[4,2]]
输出: [[1,1],[2,0],[3,3],[2,4],[4,2]]
```

**示例 2:**

![](https://assets.leetcode.com/uploads/2021/04/24/erect1-plane.jpg)

```
输入: points = [[1,2],[2,2],[4,2]]
输出: [[4,2],[2,2],[1,2]]
```

**注意:**

- `1 <= points.length <= 3000`
- `points[i].length == 2`
- `0 <= xi, yi <= 100`
- 所有给定的点都是 **唯一** 的。

## English Statement

You are given an array `trees` where `trees[i] = [xi, yi]` represents the location of a tree in the garden.

Fence the entire garden using the minimum length of rope, as it is expensive. The garden is well-fenced only if **all the trees are enclosed**.

Return *the coordinates of trees that are exactly located on the fence perimeter*. You may return the answer in **any order**.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/04/24/erect2-plane.jpg)

```
Input: trees = [[1,1],[2,2],[2,0],[2,4],[3,3],[4,2]]
Output: [[1,1],[2,0],[4,2],[3,3],[2,4]]
Explanation: All the trees will be on the perimeter of the fence except the tree at [2, 2], which will be inside the fence.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/04/24/erect1-plane.jpg)

```
Input: trees = [[1,2],[2,2],[4,2]]
Output: [[4,2],[2,2],[1,2]]
Explanation: The fence forms a line that passes through all the trees.
```

**Constraints:**

- `1 <= trees.length <= 3000`
- `trees[i].length == 2`
- `0 <= xi, yi <= 100`
- All the given positions are **unique**.

## Hints

_No hints available._

## Similar Questions

- [安装栅栏 II](https://leetcode.cn/problems/erect-the-fence-ii/) (Hard)
- [根据第 K 场考试的分数排序](https://leetcode.cn/problems/sort-the-students-by-their-kth-score/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def outerTrees(self, trees: List[List[int]]) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> outerTrees(vector<vector<int>>& trees) {
        
    }
};
```
