---
id: "1192"
slug: "critical-connections-in-a-network"
difficulty: "Hard"
category: "Algorithms"
tags: ["depth-first-search","graph","bridge-graph","biconnected-component"]
ac_rate: 58.511995916283816
likes: 321
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/critical-connections-in-a-network/"
leetcode_com_url: "https://leetcode.com/problems/critical-connections-in-a-network/"
---

# 1192. 查找集群内的关键连接 / Critical Connections in a Network

## 中文题目

力扣数据中心有 `n` 台服务器，分别按从 `0` 到 `n-1` 的方式进行了编号。它们之间以 **服务器到服务器** 的形式相互连接组成了一个内部集群，连接是无向的。用 `connections` 表示集群网络，`connections[i] = [a, b]` 表示服务器 `a` 和 `b` 之间形成连接。任何服务器都可以直接或者间接地通过网络到达任何其他服务器。

**关键连接** 是在该集群中的重要连接，假如我们将它移除，便会导致某些服务器无法访问其他服务器。

请你以任意顺序返回该集群内的所有 **关键连接** 。

**示例 1：**

**![](https://assets.leetcode.cn/aliyun-lc-upload/original_images/critical-connections-in-a-network.png)**

```
输入：n = 4, connections = [[0,1],[1,2],[2,0],[1,3]]
输出：[[1,3]]
解释：[[3,1]] 也是正确的。
```

**示例 2:**

```
输入：n = 2, connections = [[0,1]]
输出：[[0,1]]
```

**提示：**

- `2 <= n <= 105`
- `n - 1 <= connections.length <= 105`
- `0 <= ai, bi <= n - 1`
- `ai != bi`
- 不存在重复的连接

## English Statement

There are `n` servers numbered from `0` to `n - 1` connected by undirected server-to-server `connections` forming a network where `connections[i] = [ai, bi]` represents a connection between servers `ai` and `bi`. Any server can reach other servers directly or indirectly through the network.

A *critical connection* is a connection that, if removed, will make some servers unable to reach some other server.

Return all critical connections in the network in any order.

**Example 1:**

![](https://assets.leetcode.com/uploads/2019/09/03/1537_ex1_2.png)

```
Input: n = 4, connections = [[0,1],[1,2],[2,0],[1,3]]
Output: [[1,3]]
Explanation: [[3,1]] is also accepted.
```

**Example 2:**

```
Input: n = 2, connections = [[0,1]]
Output: [[0,1]]
```

**Constraints:**

- `2 <= n <= 105`
- `n - 1 <= connections.length <= 105`
- `0 <= ai, bi <= n - 1`
- `ai != bi`
- There are no repeated connections.

## Hints

- Use Tarjan's algorithm.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def criticalConnections(self, n: int, connections: List[List[int]]) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> criticalConnections(int n, vector<vector<int>>& connections) {
        
    }
};
```
