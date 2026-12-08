---
id: "2492"
slug: "minimum-score-of-a-path-between-two-cities"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","union-find","graph"]
ac_rate: 53.281988857156236
likes: 66
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-score-of-a-path-between-two-cities/"
leetcode_com_url: "https://leetcode.com/problems/minimum-score-of-a-path-between-two-cities/"
---

# 2492. 两个城市间路径的最小分数 / Minimum Score of a Path Between Two Cities

## 中文题目

给你一个正整数 `n` ，表示总共有 `n` 个城市，城市从 `1` 到 `n` 编号。给你一个二维数组 `roads` ，其中 `roads[i] = [ai, bi, distancei]` 表示城市 `ai` 和 `bi` 之间有一条 **双向** 道路，道路距离为 `distancei` 。城市构成的图不一定是连通的。

两个城市之间一条路径的 **分数** 定义为这条路径中道路的 **最小** 距离。

返回城市 `1` 和城市 `n` 之间的所有路径的 **最小** 分数。

**注意：**

- 一条路径指的是两个城市之间的道路序列。
- 一条路径可以 **多次** 包含同一条道路，你也可以沿着路径多次到达城市 `1` 和城市 `n` 。
- 测试数据保证城市 `1` 和城市`n` 之间 **至少** 有一条路径。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/10/12/graph11.png)

```
输入：n = 4, roads = [[1,2,9],[2,3,6],[2,4,5],[1,4,7]]
输出：5
解释：城市 1 到城市 4 的路径中，分数最小的一条为：1 -> 2 -> 4 。这条路径的分数是 min(9,5) = 5 。
不存在分数更小的路径。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/10/12/graph22.png)

```
输入：n = 4, roads = [[1,2,2],[1,3,4],[3,4,7]]
输出：2
解释：城市 1 到城市 4 分数最小的路径是：1 -> 2 -> 1 -> 3 -> 4 。这条路径的分数是 min(2,2,4,7) = 2 。
```

**提示：**

- `2 <= n <= 105`
- `1 <= roads.length <= 105`
- `roads[i].length == 3`
- `1 <= ai, bi <= n`
- `ai != bi`
- `1 <= distancei <= 104`
- 不会有重复的边。
- 城市 `1` 和城市 `n` 之间至少有一条路径。

## English Statement

You are given a positive integer `n` representing `n` cities numbered from `1` to `n`. You are also given a **2D** array `roads` where `roads[i] = [ai, bi, distancei]` indicates that there is a **bidirectional** road between cities `ai` and `bi` with a distance equal to `distancei`. The cities graph is not necessarily connected.

The **score** of a path between two cities is defined as the **minimum** distance of a road in this path.

Return the **minimum** possible score of a path between cities 1 and `n`.

**Note**:

- A path is a sequence of roads between two cities.
- It is allowed for a path to contain the same road **multiple** times, and you can visit cities 1 and `n` multiple times along the path.
- The test cases are generated such that there is **at least** one path between 1 and `n`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/10/12/graph11.png)

```
Input: n = 4, roads = [[1,2,9],[2,3,6],[2,4,5],[1,4,7]]
Output: 5
Explanation: The path from city 1 to 4 with the minimum score is: 1 -> 2 -> 4. The score of this path is min(9,5) = 5.
It can be shown that no other path has less score.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/10/12/graph22.png)

```
Input: n = 4, roads = [[1,2,2],[1,3,4],[3,4,7]]
Output: 2
Explanation: The path from city 1 to 4 with the minimum score is: 1 -> 2 -> 1 -> 3 -> 4. The score of this path is min(2,2,4,7) = 2.
```

**Constraints:**

- `2 <= n <= 105`
- `1 <= roads.length <= 105`
- `roads[i].length == 3`
- `1 <= ai, bi <= n`
- `ai != bi`
- `1 <= distancei <= 104`
- There are no repeated edges.
- There is at least one path between `1` and `n`.

## Hints

- Can you solve the problem if the whole graph is connected?
- Notice that if the graph is connected, you can always use any edge of the graph in your path.
- How to solve the general problem in a similar way? Remove all the nodes that are not connected to 1 and n, then apply the previous solution in the new graph.

## Similar Questions

- [检查边长度限制的路径是否存在](https://leetcode.cn/problems/checking-existence-of-edge-length-limited-paths/) (Hard)
- [检查边长度限制的路径是否存在 II](https://leetcode.cn/problems/checking-existence-of-edge-length-limited-paths-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minScore(self, n: int, roads: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minScore(int n, vector<vector<int>>& roads) {
        
    }
};
```
