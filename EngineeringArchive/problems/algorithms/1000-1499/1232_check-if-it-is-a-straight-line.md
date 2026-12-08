---
id: "1232"
slug: "check-if-it-is-a-straight-line"
difficulty: "Easy"
category: "Algorithms"
tags: ["geometry","array","math"]
ac_rate: 43.011357728698904
likes: 169
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/check-if-it-is-a-straight-line/"
leetcode_com_url: "https://leetcode.com/problems/check-if-it-is-a-straight-line/"
---

# 1232. 缀点成线 / Check If It Is a Straight Line

## 中文题目

给定一个整数数组 `coordinates` ，其中 `coordinates[i] = [x, y]` ， `[x, y]` 表示横坐标为 `x`、纵坐标为 `y` 的点。请你来判断，这些点是否在该坐标系中属于同一条直线上。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/10/19/untitled-diagram-2.jpg)

```
输入：coordinates = [[1,2],[2,3],[3,4],[4,5],[5,6],[6,7]]
输出：true
```

**示例 2：**

**![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2019/10/19/untitled-diagram-1.jpg)**

```
输入：coordinates = [[1,1],[2,2],[3,4],[4,5],[5,6],[7,7]]
输出：false
```

**提示：**

- `2 <= coordinates.length <= 1000`
- `coordinates[i].length == 2`
- `-104 <= coordinates[i][0], coordinates[i][1] <= 104`
- `coordinates` 中不含重复的点

## English Statement

You are given an integer array `coordinates`, `coordinates[i] = [x, y]`, where `[x, y]` represents the coordinate of a point. Check if these points make a straight line in the XY plane.

**Example 1:**

![](https://assets.leetcode.com/uploads/2019/10/15/untitled-diagram-2.jpg)

```
Input: coordinates = [[1,2],[2,3],[3,4],[4,5],[5,6],[6,7]]
Output: true
```

**Example 2:**

**![](https://assets.leetcode.com/uploads/2019/10/09/untitled-diagram-1.jpg)**

```
Input: coordinates = [[1,1],[2,2],[3,4],[4,5],[5,6],[7,7]]
Output: false
```

**Constraints:**

- `2 <= coordinates.length <= 1000`
- `coordinates[i].length == 2`
- `-10^4 <= coordinates[i][0], coordinates[i][1] <= 10^4`
- `coordinates` contains no duplicate point.

## Hints

- If there're only 2 points, return true.
- Check if all other points lie on the line defined by the first 2 points.
- Use cross product to check collinearity.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def checkStraightLine(self, coordinates: List[List[int]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkStraightLine(vector<vector<int>>& coordinates) {
        
    }
};
```
