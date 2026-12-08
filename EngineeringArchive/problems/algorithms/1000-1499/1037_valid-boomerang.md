---
id: "1037"
slug: "valid-boomerang"
difficulty: "Easy"
category: "Algorithms"
tags: ["geometry","array","math"]
ac_rate: 48.46506218309069
likes: 119
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/valid-boomerang/"
leetcode_com_url: "https://leetcode.com/problems/valid-boomerang/"
---

# 1037. 有效的回旋镖 / Valid Boomerang

## 中文题目

给定一个数组 `points` ，其中 `points[i] = [xi, yi]` 表示 **X-Y** 平面上的一个点，*如果这些点构成一个* **回旋镖** 则返回 `true` 。

**回旋镖** 定义为一组三个点，这些点 **各不相同** 且 **不在一条直线上** 。

**示例 1：**

```
输入：points = [[1,1],[2,3],[3,2]]
输出：true
```

**示例 2：**

```
输入：points = [[1,1],[2,2],[3,3]]
输出：false
```

**提示：**

- `points.length == 3`
- `points[i].length == 2`
- `0 <= xi, yi <= 100`

## English Statement

Given an array `points` where `points[i] = [xi, yi]` represents a point on the **X-Y** plane, return `true` *if these points are a **boomerang***.

A **boomerang** is a set of three points that are **all distinct** and **not in a straight line**.

**Example 1:**

```
Input: points = [[1,1],[2,3],[3,2]]
Output: true
```

**Example 2:**

```
Input: points = [[1,1],[2,2],[3,3]]
Output: false
```

**Constraints:**

- `points.length == 3`
- `points[i].length == 2`
- `0 <= xi, yi <= 100`

## Hints

- 3 points form a boomerang if and only if the triangle formed from them has non-zero area.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isBoomerang(self, points: list[list[int]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isBoomerang(vector<vector<int>>& points) {
        
    }
};
```
