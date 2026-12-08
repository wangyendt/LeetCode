---
id: "3275"
slug: "k-th-nearest-obstacle-queries"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","heap-priority-queue"]
ac_rate: 48.395575511992114
likes: 13
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/k-th-nearest-obstacle-queries/"
leetcode_com_url: "https://leetcode.com/problems/k-th-nearest-obstacle-queries/"
---

# 3275. 第 K 近障碍物查询 / K-th Nearest Obstacle Queries

## 中文题目

有一个无限大的二维平面。

给你一个正整数 `k` ，同时给你一个二维数组 `queries` ，包含一系列查询：

- `queries[i] = [x, y]` ：在平面上坐标 `(x, y)` 处建一个障碍物，数据保证之前的查询 **不会** 在这个坐标处建立任何障碍物。

每次查询后，你需要找到离原点第 `k` **近** 障碍物到原点的 **距离** 。

请你返回一个整数数组 `results` ，其中 `results[i]` 表示建立第 `i` 个障碍物以后，离原地第 `k` 近障碍物距离原点的距离。如果少于 `k` 个障碍物，`results[i] == -1` 。

**注意**，一开始 **没有** 任何障碍物。

坐标在 `(x, y)` 处的点距离原点的距离定义为 `|x| + |y|` 。

**示例 1：**

**输入：**queries = \[\[1,2\],\[3,4\],\[2,3\],\[-3,0\]\], k = 2

**输出：**\[-1,7,5,3\]

**解释：**

最初，不存在障碍物。

- `queries[0]` 之后，少于 2 个障碍物。
- `queries[1]` 之后， 两个障碍物距离原点的距离分别为 3 和 7 。
- `queries[2]` 之后，障碍物距离原点的距离分别为 3 ，5 和 7 。
- `queries[3]` 之后，障碍物距离原点的距离分别为 3，3，5 和 7 。

**示例 2：**

**输入：**queries = \[\[5,5\],\[4,4\],\[3,3\]\], k = 1

**输出：**\[10,8,6\]

**解释：**

- `queries[0]` 之后，只有一个障碍物，距离原点距离为 10 。
- `queries[1]` 之后，障碍物距离原点距离分别为 8 和 10 。
- `queries[2]` 之后，障碍物距离原点的距离分别为 6， 8 和10 。

**提示：**

- `1 <= queries.length <= 2 * 105`
- 所有 `queries[i]` 互不相同。
- `-109 <= queries[i][0], queries[i][1] <= 109`
- `1 <= k <= 105`

## English Statement

There is an infinite 2D plane.

You are given a positive integer `k`. You are also given a 2D array `queries`, which contains the following queries:

- `queries[i] = [x, y]`: Build an obstacle at coordinate `(x, y)` in the plane. It is guaranteed that there is **no** obstacle at this coordinate when this query is made.

After each query, you need to find the **distance** of the `kth` **nearest** obstacle from the origin.

Return an integer array `results` where `results[i]` denotes the `kth` nearest obstacle after query `i`, or `results[i] == -1` if there are less than `k` obstacles.

**Note** that initially there are **no** obstacles anywhere.

The **distance** of an obstacle at coordinate `(x, y)` from the origin is given by `|x| + |y|`.

**Example 1:**

**Input:** queries = \[\[1,2\],\[3,4\],\[2,3\],\[-3,0\]\], k = 2

**Output:** \[-1,7,5,3\]

**Explanation:**

- Initially, there are 0 obstacles.
- After `queries[0]`, there are less than 2 obstacles.
- After `queries[1]`, there are obstacles at distances 3 and 7.
- After `queries[2]`, there are obstacles at distances 3, 5, and 7.
- After `queries[3]`, there are obstacles at distances 3, 3, 5, and 7.

**Example 2:**

**Input:** queries = \[\[5,5\],\[4,4\],\[3,3\]\], k = 1

**Output:** \[10,8,6\]

**Explanation:**

- After `queries[0]`, there is an obstacle at distance 10.
- After `queries[1]`, there are obstacles at distances 8 and 10.
- After `queries[2]`, there are obstacles at distances 6, 8, and 10.

**Constraints:**

- `1 <= queries.length <= 2 * 105`
- All `queries[i]` are unique.
- `-109 <= queries[i][0], queries[i][1] <= 109`
- `1 <= k <= 105`

## Hints

- Consider if there are more than `k` obstacles. Can the `k + 1th` obstacle ever be the answer to any query?
- Maintain a max heap of size `k`, thus heap will contain minimum element at the top in that queue.
- Remove top element and insert new element from input array if current max is larger than this.

## Similar Questions

- [最接近原点的 K 个点](https://leetcode.cn/problems/k-closest-points-to-origin/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def resultsArray(self, queries: List[List[int]], k: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> resultsArray(vector<vector<int>>& queries, int k) {
        
    }
};
```
