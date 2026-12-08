---
id: "3067"
slug: "count-pairs-of-connectable-servers-in-a-weighted-tree-network"
difficulty: "Medium"
category: "Algorithms"
tags: ["tree","depth-first-search","array"]
ac_rate: 73.49050698935949
likes: 62
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-pairs-of-connectable-servers-in-a-weighted-tree-network/"
leetcode_com_url: "https://leetcode.com/problems/count-pairs-of-connectable-servers-in-a-weighted-tree-network/"
---

# 3067. 在带权树网络中统计可连接服务器对数目 / Count Pairs of Connectable Servers in a Weighted Tree Network

## 中文题目

给你一棵无根带权树，树中总共有 `n` 个节点，分别表示 `n` 个服务器，服务器从 `0` 到 `n - 1` 编号。同时给你一个数组 `edges` ，其中 `edges[i] = [ai, bi, weighti]` 表示节点 `ai` 和 `bi` 之间有一条双向边，边的权值为 `weighti` 。再给你一个整数 `signalSpeed` 。

如果两台服务器 `a` 和 `b` 是通过服务器 `c` **可连接的**，则：

- `a < b` ，`a != c` 且 `b != c` 。
- 从 `c` 到 `a` 的距离是可以被 `signalSpeed` 整除的。
- 从 `c` 到 `b` 的距离是可以被 `signalSpeed` 整除的。
- 从 `c` 到 `b` 的路径与从 `c` 到 `a` 的路径没有任何公共边。

请你返回一个长度为 `n` 的整数数组 `count` ，其中 `count[i]` 表示通过服务器 `i` **可连接** 的服务器对的 **数目** 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2024/01/21/example22.png)

```
输入：edges = [[0,1,1],[1,2,5],[2,3,13],[3,4,9],[4,5,2]], signalSpeed = 1
输出：[0,4,6,6,4,0]
解释：由于 signalSpeed 等于 1 ，count[c] 等于所有从 c 开始且没有公共边的路径对数目。
在输入图中，count[c] 等于服务器 c 左边服务器数目乘以右边服务器数目。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2024/01/21/example11.png)

```
输入：edges = [[0,6,3],[6,5,3],[0,3,1],[3,2,7],[3,1,6],[3,4,2]], signalSpeed = 3
输出：[2,0,0,0,0,0,2]
解释：通过服务器 0 ，有 2 个可连接服务器对(4, 5) 和 (4, 6) 。
通过服务器 6 ，有 2 个可连接服务器对 (4, 5) 和 (0, 5) 。
所有服务器对都必须通过服务器 0 或 6 才可连接，所以其他服务器对应的可连接服务器对数目都为 0 。
```

**提示：**

- `2 <= n <= 1000`
- `edges.length == n - 1`
- `edges[i].length == 3`
- `0 <= ai, bi < n`
- `edges[i] = [ai, bi, weighti]`
- `1 <= weighti <= 106`
- `1 <= signalSpeed <= 106`
- 输入保证 `edges` 构成一棵合法的树。

## English Statement

You are given an unrooted weighted tree with `n` vertices representing servers numbered from `0` to `n - 1`, an array `edges` where `edges[i] = [ai, bi, weighti]` represents a bidirectional edge between vertices `ai` and `bi` of weight `weighti`. You are also given an integer `signalSpeed`.

Two servers `a` and `b` are **connectable** through a server `c` if:

- `a < b`, `a != c` and `b != c`.
- The distance from `c` to `a` is divisible by `signalSpeed`.
- The distance from `c` to `b` is divisible by `signalSpeed`.
- The path from `c` to `b` and the path from `c` to `a` do not share any edges.

Return *an integer array* `count` *of length* `n` *where* `count[i]` *is the **number** of server pairs that are **connectable** through* *the server* `i`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2024/01/21/example22.png)

```
Input: edges = [[0,1,1],[1,2,5],[2,3,13],[3,4,9],[4,5,2]], signalSpeed = 1
Output: [0,4,6,6,4,0]
Explanation: Since signalSpeed is 1, count[c] is equal to the number of pairs of paths that start at c and do not share any edges.
In the case of the given path graph, count[c] is equal to the number of servers to the left of c multiplied by the servers to the right of c.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2024/01/21/example11.png)

```
Input: edges = [[0,6,3],[6,5,3],[0,3,1],[3,2,7],[3,1,6],[3,4,2]], signalSpeed = 3
Output: [2,0,0,0,0,0,2]
Explanation: Through server 0, there are 2 pairs of connectable servers: (4, 5) and (4, 6).
Through server 6, there are 2 pairs of connectable servers: (4, 5) and (0, 5).
It can be shown that no two servers are connectable through servers other than 0 and 6.
```

**Constraints:**

- `2 <= n <= 1000`
- `edges.length == n - 1`
- `edges[i].length == 3`
- `0 <= ai, bi < n`
- `edges[i] = [ai, bi, weighti]`
- `1 <= weighti <= 106`
- `1 <= signalSpeed <= 106`
- The input is generated such that `edges` represents a valid tree.

## Hints

- Take each node as the root of the tree, run DFS, and save for each node `i`, the number of nodes in the subtree rooted at `i` whose distance to the root is divisible by `signalSpeed`.
- If the root has `m` children named `c1, c2, …, cm` that respectively have `num[c1], num[c2], …, num[cm]` nodes in their subtrees whose distance is divisible by signalSpeed. Then, there are `((S - num[ci]) * num[ci]) / 2`that are connectable through the root that we have fixed, where `S` is the sum of `num[ci]`.

## Similar Questions

- [最小高度树](https://leetcode.cn/problems/minimum-height-trees/) (Medium)
- [树中距离之和](https://leetcode.cn/problems/sum-of-distances-in-tree/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countPairsOfConnectableServers(self, edges: List[List[int]], signalSpeed: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> countPairsOfConnectableServers(vector<vector<int>>& edges, int signalSpeed) {
        
    }
};
```
