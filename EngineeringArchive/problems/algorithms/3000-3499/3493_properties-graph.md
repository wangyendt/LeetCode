---
id: "3493"
slug: "properties-graph"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","union-find","graph","array","hash-table"]
ac_rate: 56.31630488003917
likes: 25
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/properties-graph/"
leetcode_com_url: "https://leetcode.com/problems/properties-graph/"
---

# 3493. 属性图 / Properties Graph

## 中文题目

给你一个二维整数数组 `properties`，其维度为 `n x m`，以及一个整数 `k`。

定义一个函数 `intersect(a, b)`，它返回数组 `a` 和 `b` 中 **共有的不同整数的数量** 。

构造一个 **无向图**，其中每个索引 `i` 对应 `properties[i]`。如果且仅当 `intersect(properties[i], properties[j]) >= k`（其中 `i` 和 `j` 的范围为 `[0, n - 1]` 且 `i != j`），节点 `i` 和节点 `j` 之间有一条边。

返回结果图中 **连通分量** 的数量。

**示例 1：**

**输入：** properties = \[\[1,2\],\[1,1\],\[3,4\],\[4,5\],\[5,6\],\[7,7\]\], k = 1

**输出：** 3

**解释：**

生成的图有 3 个连通分量：

![](https://pic.leetcode.cn/1742665594-CDVPWz-image.png)

**示例 2：**

**输入：** properties = \[\[1,2,3\],\[2,3,4\],\[4,3,5\]\], k = 2

**输出：** 1

**解释：**

生成的图有 1 个连通分量：

![](https://pic.leetcode.cn/1742665565-NzYlYH-screenshot-from-2025-02-27-23-58-34.png)

**示例 3：**

**输入：** properties = \[\[1,1\],\[1,1\]\], k = 2

**输出：** 2

**解释：**

`intersect(properties[0], properties[1]) = 1`，小于 `k`。因此在图中 `properties[0]` 和 `properties[1]` 之间没有边。

**提示：**

- `1 <= n == properties.length <= 100`
- `1 <= m == properties[i].length <= 100`
- `1 <= properties[i][j] <= 100`
- `1 <= k <= m`

## English Statement

You are given a 2D integer array `properties` having dimensions `n x m` and an integer `k`.

Define a function `intersect(a, b)` that returns the **number of distinct integers** common to both arrays `a` and `b`.

Construct an **undirected** graph where each index `i` corresponds to `properties[i]`. There is an edge between node `i` and node `j` if and only if `intersect(properties[i], properties[j]) >= k`, where `i` and `j` are in the range `[0, n - 1]` and `i != j`.

Return the number of **connected components** in the resulting graph.

**Example 1:**

**Input:** properties = \[\[1,2\],\[1,1\],\[3,4\],\[4,5\],\[5,6\],\[7,7\]\], k = 1

**Output:** 3

**Explanation:**

The graph formed has 3 connected components:

![](https://assets.leetcode.com/uploads/2025/02/27/image.png)

**Example 2:**

**Input:** properties = \[\[1,2,3\],\[2,3,4\],\[4,3,5\]\], k = 2

**Output:** 1

**Explanation:**

The graph formed has 1 connected component:

![](https://assets.leetcode.com/uploads/2025/02/27/screenshot-from-2025-02-27-23-58-34.png)

**Example 3:**

**Input:** properties = \[\[1,1\],\[1,1\]\], k = 2

**Output:** 2

**Explanation:**

`intersect(properties[0], properties[1]) = 1`, which is less than `k`. This means there is no edge between `properties[0]` and `properties[1]` in the graph.

**Constraints:**

- `1 <= n == properties.length <= 100`
- `1 <= m == properties[i].length <= 100`
- `1 <= properties[i][j] <= 100`
- `1 <= k <= m`

## Hints

- How can we optimally find the intersection of two arrays? One way is to use `len(set(a) & set(b))`.
- For connected components, think about using DFS, BFS, or DSU.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numberOfComponents(self, properties: List[List[int]], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfComponents(vector<vector<int>>& properties, int k) {
        
    }
};
```
