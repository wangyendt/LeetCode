---
id: "3244"
slug: "shortest-distance-after-road-addition-queries-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","graph","array","ordered-set"]
ac_rate: 47.549019607843135
likes: 52
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/shortest-distance-after-road-addition-queries-ii/"
leetcode_com_url: "https://leetcode.com/problems/shortest-distance-after-road-addition-queries-ii/"
---

# 3244. 新增道路查询后的最短距离 II / Shortest Distance After Road Addition Queries II

## 中文题目

给你一个整数 `n` 和一个二维整数数组 `queries`。

有 `n` 个城市，编号从 `0` 到 `n - 1`。初始时，每个城市 `i` 都有一条**单向**道路通往城市 `i + 1`（ `0 <= i < n - 1`）。

`queries[i] = [ui, vi]` 表示新建一条从城市 `ui` 到城市 `vi` 的**单向**道路。每次查询后，你需要找到从城市 `0` 到城市 `n - 1` 的**最短路径**的**长度**。

所有查询中不会存在两个查询都满足 `queries[i][0] < queries[j][0] < queries[i][1] < queries[j][1]`。

返回一个数组 `answer`，对于范围 `[0, queries.length - 1]` 中的每个 `i`，`answer[i]` 是处理完**前** `i + 1` 个查询后，从城市 `0` 到城市 `n - 1` 的最短路径的*长度*。

**示例 1：**

**输入：** n = 5, queries = \[\[2, 4\], \[0, 2\], \[0, 4\]\]

**输出：** \[3, 2, 1\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/06/28/image8.jpg)

新增一条从 2 到 4 的道路后，从 0 到 4 的最短路径长度为 3。

![](https://assets.leetcode.com/uploads/2024/06/28/image9.jpg)

新增一条从 0 到 2 的道路后，从 0 到 4 的最短路径长度为 2。

![](https://assets.leetcode.com/uploads/2024/06/28/image10.jpg)

新增一条从 0 到 4 的道路后，从 0 到 4 的最短路径长度为 1。

**示例 2：**

**输入：** n = 4, queries = \[\[0, 3\], \[0, 2\]\]

**输出：** \[1, 1\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/06/28/image11.jpg)

新增一条从 0 到 3 的道路后，从 0 到 3 的最短路径长度为 1。

![](https://assets.leetcode.com/uploads/2024/06/28/image12.jpg)

新增一条从 0 到 2 的道路后，从 0 到 3 的最短路径长度仍为 1。

**提示:**

- `3 <= n <= 105`
- `1 <= queries.length <= 105`
- `queries[i].length == 2`
- `0 <= queries[i][0] < queries[i][1] < n`
- `1 < queries[i][1] - queries[i][0]`
- 查询中不存在重复的道路。
- 不存在两个查询都满足 `i != j` 且 `queries[i][0] < queries[j][0] < queries[i][1] < queries[j][1]`。

## English Statement

You are given an integer `n` and a 2D integer array `queries`.

There are `n` cities numbered from `0` to `n - 1`. Initially, there is a **unidirectional** road from city `i` to city `i + 1` for all `0 <= i < n - 1`.

`queries[i] = [ui, vi]` represents the addition of a new **unidirectional** road from city `ui` to city `vi`. After each query, you need to find the **length** of the **shortest path** from city `0` to city `n - 1`.

There are no two queries such that `queries[i][0] < queries[j][0] < queries[i][1] < queries[j][1]`.

Return an array `answer` where for each `i` in the range `[0, queries.length - 1]`, `answer[i]` is the *length of the shortest path* from city `0` to city `n - 1` after processing the **first** `i + 1` queries.

**Example 1:**

**Input:** n = 5, queries = \[\[2,4\],\[0,2\],\[0,4\]\]

**Output:** \[3,2,1\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/06/28/image8.jpg)

After the addition of the road from 2 to 4, the length of the shortest path from 0 to 4 is 3.

![](https://assets.leetcode.com/uploads/2024/06/28/image9.jpg)

After the addition of the road from 0 to 2, the length of the shortest path from 0 to 4 is 2.

![](https://assets.leetcode.com/uploads/2024/06/28/image10.jpg)

After the addition of the road from 0 to 4, the length of the shortest path from 0 to 4 is 1.

**Example 2:**

**Input:** n = 4, queries = \[\[0,3\],\[0,2\]\]

**Output:** \[1,1\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/06/28/image11.jpg)

After the addition of the road from 0 to 3, the length of the shortest path from 0 to 3 is 1.

![](https://assets.leetcode.com/uploads/2024/06/28/image12.jpg)

After the addition of the road from 0 to 2, the length of the shortest path remains 1.

**Constraints:**

- `3 <= n <= 105`
- `1 <= queries.length <= 105`
- `queries[i].length == 2`
- `0 <= queries[i][0] < queries[i][1] < n`
- `1 < queries[i][1] - queries[i][0]`
- There are no repeated roads among the queries.
- There are no two queries such that `i != j` and `queries[i][0] < queries[j][0] < queries[i][1] < queries[j][1]`.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def shortestDistanceAfterQueries(self, n: int, queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> shortestDistanceAfterQueries(int n, vector<vector<int>>& queries) {
        
    }
};
```
