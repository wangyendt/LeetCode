---
id: "149"
slug: "max-points-on-a-line"
difficulty: "Hard"
category: "Algorithms"
tags: ["geometry","array","hash-table","math","greatest-common-divisor","euclidean-algorithm"]
ac_rate: 43.642037372681024
likes: 643
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/max-points-on-a-line/"
leetcode_com_url: "https://leetcode.com/problems/max-points-on-a-line/"
---

# 149. 直线上最多的点数 / Max Points on a Line

## 中文题目

给你一个数组 `points` ，其中 `points[i] = [xi, yi]` 表示 **X-Y** 平面上的一个点。求最多有多少个点在同一条直线上。

**示例 1：**

![](https://assets.leetcode.com/uploads/2021/02/25/plane1.jpg)

```
输入：points = [[1,1],[2,2],[3,3]]
输出：3
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2021/02/25/plane2.jpg)

```
输入：points = [[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]]
输出：4
```

**提示：**

- `1 <= points.length <= 300`
- `points[i].length == 2`
- `-104 <= xi, yi <= 104`
- `points` 中的所有点 **互不相同**

## English Statement

Given an array of `points` where `points[i] = [xi, yi]` represents a point on the **X-Y** plane, return *the maximum number of points that lie on the same straight line*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/02/25/plane1.jpg)

```
Input: points = [[1,1],[2,2],[3,3]]
Output: 3
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/02/25/plane2.jpg)

```
Input: points = [[1,1],[3,2],[5,3],[4,1],[2,3],[1,4]]
Output: 4
```

**Constraints:**

- `1 <= points.length <= 300`
- `points[i].length == 2`
- `-104 <= xi, yi <= 104`
- All the `points` are **unique**.

## Hints

_No hints available._

## Similar Questions

- [直线镜像](https://leetcode.cn/problems/line-reflection/) (Medium)
- [穿过所有点的所需最少直线数量](https://leetcode.cn/problems/minimum-number-of-lines-to-cover-points/) (Medium)
- [表示一个折线图的最少线段数](https://leetcode.cn/problems/minimum-lines-to-represent-a-line-chart/) (Medium)
- [统计特殊子序列的数目](https://leetcode.cn/problems/count-special-subsequences/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxPoints(vector<vector<int>>& points) {
        
    }
};
```
