---
id: "面试题 04.01"
slug: "route-between-nodes-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["depth-first-search","breadth-first-search","graph"]
ac_rate: 52.826155469381604
likes: 99
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/route-between-nodes-lcci/"
leetcode_com_url: "https://leetcode.com/problems/route-between-nodes-lcci/"
---

# 面试题 04.01. 节点间通路 / Route Between Nodes LCCI 

## 中文题目

节点间通路。给定有向图，设计一个算法，找出两个节点之间是否存在一条路径。

**示例 1：**

```
 输入：n = 3, graph = [[0, 1], [0, 2], [1, 2], [1, 2]], start = 0, target = 2
 输出：true
```

**示例 2：**

```
 输入：n = 5, graph = [[0, 1], [0, 2], [0, 4], [0, 4], [0, 1], [1, 3], [1, 4], [1, 3], [2, 3], [3, 4]], start = 0, target = 4
 输出：true
```

**提示：**

1. 节点数量n在\[0, 1e5\]范围内。
2. 节点编号大于等于 0 小于 n。
3. 图中可能存在自环和平行边。

## English Statement

Given a directed graph, design an algorithm to find out whether there is a route between two nodes.

**Example1:**

```
 Input: n = 3, graph = [[0, 1], [0, 2], [1, 2], [1, 2]], start = 0, target = 2
 Output: true
```

**Example2:**

```
 Input: n = 5, graph = [[0, 1], [0, 2], [0, 4], [0, 4], [0, 1], [1, 3], [1, 4], [1, 3], [2, 3], [3, 4]], start = 0, target = 4
 Output true
```

**Note:**

1. `0 <= n <= 100000`
2. All node numbers are within the range \[0, n\].
3. There might be self cycles and duplicated edges.

## Hints

- 有两个众所周知的算法可以做到这一点。其利弊是什么？

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findWhetherExistsPath(self, n: int, graph: List[List[int]], start: int, target: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool findWhetherExistsPath(int n, vector<vector<int>>& graph, int start, int target) {
        
    }
};
```
