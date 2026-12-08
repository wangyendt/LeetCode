---
id: "2857"
slug: "count-pairs-of-points-with-distance-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","hash-table"]
ac_rate: 45.43054797014382
likes: 22
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-pairs-of-points-with-distance-k/"
leetcode_com_url: "https://leetcode.com/problems/count-pairs-of-points-with-distance-k/"
---

# 2857. 统计距离为 k 的点对 / Count Pairs of Points With Distance k

## 中文题目

给你一个 **二维** 整数数组 `coordinates` 和一个整数 `k` ，其中 `coordinates[i] = [xi, yi]` 是第 `i` 个点在二维平面里的坐标。

我们定义两个点 `(x1, y1)` 和 `(x2, y2)` 的 **距离** 为 `(x1 XOR x2) + (y1 XOR y2)` ，`XOR` 指的是按位异或运算。

请你返回满足 `i < j` 且点 `i` 和点 `j`之间距离为 `k` 的点对数目。

**示例 1：**

```
输入：coordinates = [[1,2],[4,2],[1,3],[5,2]], k = 5
输出：2
解释：以下点对距离为 k ：
- (0, 1)：(1 XOR 4) + (2 XOR 2) = 5 。
- (2, 3)：(1 XOR 5) + (3 XOR 2) = 5 。
```

**示例 2：**

```
输入：coordinates = [[1,3],[1,3],[1,3],[1,3],[1,3]], k = 0
输出：10
解释：任何两个点之间的距离都为 0 ，所以总共有 10 组点对。
```

**提示：**

- `2 <= coordinates.length <= 50000`
- `0 <= xi, yi <= 106`
- `0 <= k <= 100`

## English Statement

You are given a **2D** integer array `coordinates` and an integer `k`, where `coordinates[i] = [xi, yi]` are the coordinates of the `ith` point in a 2D plane.

We define the **distance** between two points `(x1, y1)` and `(x2, y2)` as `(x1 XOR x2) + (y1 XOR y2)` where `XOR` is the bitwise `XOR` operation.

Return *the number of pairs* `(i, j)` *such that* `i < j` *and the distance between points* `i` *and* `j` *is equal to* `k`.

**Example 1:**

```
Input: coordinates = [[1,2],[4,2],[1,3],[5,2]], k = 5
Output: 2
Explanation: We can choose the following pairs:
- (0,1): Because we have (1 XOR 4) + (2 XOR 2) = 5.
- (2,3): Because we have (1 XOR 5) + (3 XOR 2) = 5.
```

**Example 2:**

```
Input: coordinates = [[1,3],[1,3],[1,3],[1,3],[1,3]], k = 0
Output: 10
Explanation: Any two chosen pairs will have a distance of 0. There are 10 ways to choose two pairs.
```

**Constraints:**

- `2 <= coordinates.length <= 50000`
- `0 <= xi, yi <= 106`
- `0 <= k <= 100`

## Hints

- Suppose that `x = x1 XOR x2` and y = y<sub>1</sub> XOR y<sub>2</sub> then we can get `x2 = x XOR x1` and `y2 = y XOR y1`.
- We are supposed to have k = x + y so we can get `x2 = x XOR x1` and `y2 = (k - x) XOR y1`.
- We can iterate over all possible values of `x` and count the number of points `(x1, x2)` and `(x2, y2)`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countPairs(self, coordinates: List[List[int]], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countPairs(vector<vector<int>>& coordinates, int k) {
        
    }
};
```
