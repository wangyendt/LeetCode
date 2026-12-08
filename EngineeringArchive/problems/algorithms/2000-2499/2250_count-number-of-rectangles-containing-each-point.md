---
id: "2250"
slug: "count-number-of-rectangles-containing-each-point"
difficulty: "Medium"
category: "Algorithms"
tags: ["binary-indexed-tree","array","hash-table","binary-search","sorting"]
ac_rate: 38.16320333174266
likes: 60
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-number-of-rectangles-containing-each-point/"
leetcode_com_url: "https://leetcode.com/problems/count-number-of-rectangles-containing-each-point/"
---

# 2250. 统计包含每个点的矩形数目 / Count Number of Rectangles Containing Each Point

## 中文题目

给你一个二维整数数组 `rectangles` ，其中 `rectangles[i] = [li, hi]` 表示第 `i` 个矩形长为 `li` 高为 `hi` 。给你一个二维整数数组 `points` ，其中 `points[j] = [xj, yj]` 是坐标为 `(xj, yj)` 的一个点。

第 `i` 个矩形的 **左下角** 在 `(0, 0)` 处，**右上角** 在 `(li, hi)` 。

请你返回一个整数数组 `count` ，长度为 `points.length`，其中 `count[j]`是 **包含** 第 `j` 个点的矩形数目。

如果 `0 <= xj <= li` 且 `0 <= yj <= hi` ，那么我们说第 `i` 个矩形包含第 `j` 个点。如果一个点刚好在矩形的 **边上** ，这个点也被视为被矩形包含。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/03/02/example1.png)

```
输入：rectangles = [[1,2],[2,3],[2,5]], points = [[2,1],[1,4]]
输出：[2,1]
解释：
第一个矩形不包含任何点。
第二个矩形只包含一个点 (2, 1) 。
第三个矩形包含点 (2, 1) 和 (1, 4) 。
包含点 (2, 1) 的矩形数目为 2 。
包含点 (1, 4) 的矩形数目为 1 。
所以，我们返回 [2, 1] 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/03/02/example2.png)

```
输入：rectangles = [[1,1],[2,2],[3,3]], points = [[1,3],[1,1]]
输出：[1,3]
解释：
第一个矩形只包含点 (1, 1) 。
第二个矩形只包含点 (1, 1) 。
第三个矩形包含点 (1, 3) 和 (1, 1) 。
包含点 (1, 3) 的矩形数目为 1 。
包含点 (1, 1) 的矩形数目为 3 。
所以，我们返回 [1, 3] 。
```

**提示：**

- `1 <= rectangles.length, points.length <= 5 * 104`
- `rectangles[i].length == points[j].length == 2`
- `1 <= li, xj <= 109`
- `1 <= hi, yj <= 100`
- 所有 `rectangles` **互不相同** 。
- 所有 `points` **互不相同** 。

## English Statement

You are given a 2D integer array `rectangles` where `rectangles[i] = [li, hi]` indicates that `ith` rectangle has a length of `li` and a height of `hi`. You are also given a 2D integer array `points` where `points[j] = [xj, yj]` is a point with coordinates `(xj, yj)`.

The `ith` rectangle has its **bottom-left corner** point at the coordinates `(0, 0)` and its **top-right corner** point at `(li, hi)`.

Return *an integer array* `count` *of length* `points.length` *where* `count[j]` *is the number of rectangles that **contain** the* `jth` *point.*

The `ith` rectangle **contains** the `jth` point if `0 <= xj <= li` and `0 <= yj <= hi`. Note that points that lie on the **edges** of a rectangle are also considered to be contained by that rectangle.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/03/02/example1.png)

```
Input: rectangles = [[1,2],[2,3],[2,5]], points = [[2,1],[1,4]]
Output: [2,1]
Explanation: 
The first rectangle contains no points.
The second rectangle contains only the point (2, 1).
The third rectangle contains the points (2, 1) and (1, 4).
The number of rectangles that contain the point (2, 1) is 2.
The number of rectangles that contain the point (1, 4) is 1.
Therefore, we return [2, 1].
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/03/02/example2.png)

```
Input: rectangles = [[1,1],[2,2],[3,3]], points = [[1,3],[1,1]]
Output: [1,3]
Explanation:
The first rectangle contains only the point (1, 1).
The second rectangle contains only the point (1, 1).
The third rectangle contains the points (1, 3) and (1, 1).
The number of rectangles that contain the point (1, 3) is 1.
The number of rectangles that contain the point (1, 1) is 3.
Therefore, we return [1, 3].
```

**Constraints:**

- `1 <= rectangles.length, points.length <= 5 * 104`
- `rectangles[i].length == points[j].length == 2`
- `1 <= li, xj <= 109`
- `1 <= hi, yj <= 100`
- All the `rectangles` are **unique**.
- All the `points` are **unique**.

## Hints

- The heights of the rectangles and the y-coordinates of the points are only at most 100, so for each point, we can iterate over the possible heights of the rectangles that contain a given point.
- For a given point and height, can we efficiently count how many rectangles with that height contain our point?
- Sort the rectangles at each height and use binary search.

## Similar Questions

- [统计一个圆中点的数目](https://leetcode.cn/problems/queries-on-number-of-points-inside-a-circle/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countRectangles(self, rectangles: List[List[int]], points: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> countRectangles(vector<vector<int>>& rectangles, vector<vector<int>>& points) {
        
    }
};
```
