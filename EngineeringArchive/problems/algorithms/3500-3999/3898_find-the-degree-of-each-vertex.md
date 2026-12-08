---
id: "3898"
slug: "find-the-degree-of-each-vertex"
difficulty: "Easy"
category: "Algorithms"
tags: ["graph","array","matrix"]
ac_rate: 88.79400124973964
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-degree-of-each-vertex/"
leetcode_com_url: "https://leetcode.com/problems/find-the-degree-of-each-vertex/"
---

# 3898. 统计每个顶点的度 / Find the Degree of Each Vertex

## 中文题目

给你一个大小为 `n x n` 的二维整数数组 `matrix`，以邻接矩阵形式表示一个 **无向图**。该图包含 `n` 个顶点，编号从 0 到 `n - 1`。

- `matrix[i][j] = 1` 表示顶点 `i` 与顶点 `j` 之间存在一条边。
- `matrix[i][j] = 0` 表示顶点 `i` 与顶点 `j` 之间不存在边。

顶点的 **度（degree）**定义为与该顶点相连的边的数量。

请返回一个长度为 `n` 的整数数组 `ans`，其中 `ans[i]` 表示顶点 `i` 的度。

**示例 1：**

![](https://assets.leetcode.com/uploads/2026/03/14/g41f.png)

**输入：** matrix = \[\[0,1,1\],\[1,0,1\],\[1,1,0\]\]

**输出：** \[2,2,2\]

**解释：**

- 顶点 0 与顶点 1 和 2 相连，因此其度为 2。
- 顶点 1 与顶点 0 和 2 相连，因此其度为 2。
- 顶点 2 与顶点 0 和 1 相连，因此其度为 2。

因此，答案为 `[2, 2, 2]`。

**示例 2：**

![](https://assets.leetcode.com/uploads/2026/03/14/g42f.png)

**输入：** matrix = \[\[0,1,0\],\[1,0,0\],\[0,0,0\]\]

**输出：** \[1,1,0\]

**解释：**

- 顶点 0 与顶点 1 相连，因此其度为 1。
- 顶点 1 与顶点 0 相连，因此其度为 1。
- 顶点 2 没有与任何顶点相连，因此其度为 0。

因此，答案为 `[1, 1, 0]`。

**示例 3：**

**输入：** matrix = \[\[0\]\]

**输出：** \[0\]

**解释：**

图中只有一个顶点，且没有任何边与其相连，因此答案为 `[0]`。

**提示：**

- `1 <= n == matrix.length == matrix[i].length <= 100`
- `matrix[i][i] == 0`
- `matrix[i][j]` 仅为 0 或 1
- `matrix[i][j] == matrix[j][i]`

## English Statement

You are given a 2D integer array `matrix` of size `n x n` representing the adjacency matrix of an undirected graph with `n` vertices labeled from 0 to `n - 1`.

- `matrix[i][j] = 1` indicates that there is an edge between vertices `i` and `j`.
- `matrix[i][j] = 0` indicates that there is no edge between vertices `i` and `j`.

The **degree** of a vertex is the number of edges connected to it.

Return an integer array `ans` of size `n` where `ans[i]` represents the degree of vertex `i`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2026/03/14/g41f.png)

**Input:** matrix = \[\[0,1,1\],\[1,0,1\],\[1,1,0\]\]

**Output:** \[2,2,2\]

**Explanation:**

- Vertex 0 is connected to vertices 1 and 2, so its degree is 2.
- Vertex 1 is connected to vertices 0 and 2, so its degree is 2.
- Vertex 2 is connected to vertices 0 and 1, so its degree is 2.

Thus, the answer is `[2, 2, 2]`.

**Example 2:**

![](https://assets.leetcode.com/uploads/2026/03/14/g42f.png)

**Input:** matrix = \[\[0,1,0\],\[1,0,0\],\[0,0,0\]\]

**Output:** \[1,1,0\]

**Explanation:**

- Vertex 0 is connected to vertex 1, so its degree is 1.
- Vertex 1 is connected to vertex 0, so its degree is 1.
- Vertex 2 is not connected to any vertex, so its degree is 0.

Thus, the answer is `[1, 1, 0]`.

**Example 3:**

**Input:** matrix = \[\[0\]\]

**Output:** \[0\]

**Explanation:**

There is only one vertex and it has no edges connected to it. Thus, the answer is `[0]`.

**Constraints:**

- `1 <= n == matrix.length == matrix[i].length <= 100`​​​​​​​
- `​​​​​​​matrix[i][i] == 0`
- `matrix[i][j]` is either 0 or 1
- `matrix[i][j] == matrix[j][i]`

## Hints

- The degree of node `i` is the sum of row `i` in the matrix

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findDegrees(self, matrix: list[list[int]]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findDegrees(vector<vector<int>>& matrix) {
        
    }
};
```
