---
id: "834"
slug: "sum-of-distances-in-tree"
difficulty: "Hard"
category: "Algorithms"
tags: ["tree","depth-first-search","graph","dynamic-programming","dp-on-trees"]
ac_rate: 62.20672636518293
likes: 555
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-distances-in-tree/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-distances-in-tree/"
---

# 834. 树中距离之和 / Sum of Distances in Tree

## 中文题目

给定一个无向、连通的树。树中有 `n` 个标记为 `0...n-1` 的节点以及 `n-1` 条边 。

给定整数 `n` 和数组 `edges` ， `edges[i] = [ai, bi]`表示树中的节点 `ai` 和 `bi` 之间有一条边。

返回长度为 `n` 的数组 `answer` ，其中 `answer[i]` 是树中第 `i` 个节点与所有其他节点之间的距离之和。

**示例 1:**

![](https://assets.leetcode.com/uploads/2021/07/23/lc-sumdist1.jpg)

```
输入: n = 6, edges = [[0,1],[0,2],[2,3],[2,4],[2,5]]
输出: [8,12,6,10,10,10]
解释: 树如图所示。
我们可以计算出 dist(0,1) + dist(0,2) + dist(0,3) + dist(0,4) + dist(0,5) 
也就是 1 + 1 + 2 + 2 + 2 = 8。 因此，answer[0] = 8，以此类推。
```

**示例 2:**

![](https://assets.leetcode.com/uploads/2021/07/23/lc-sumdist2.jpg)

```
输入: n = 1, edges = []
输出: [0]
```

**示例 3:**

![](https://assets.leetcode.com/uploads/2021/07/23/lc-sumdist3.jpg)

```
输入: n = 2, edges = [[1,0]]
输出: [1,1]
```

**提示:**

- `1 <= n <= 3 * 104`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `0 <= ai, bi < n`
- `ai != bi`
- 给定的输入保证为有效的树

## English Statement

There is an undirected connected tree with `n` nodes labeled from `0` to `n - 1` and `n - 1` edges.

You are given the integer `n` and the array `edges` where `edges[i] = [ai, bi]` indicates that there is an edge between nodes `ai` and `bi` in the tree.

Return an array `answer` of length `n` where `answer[i]` is the sum of the distances between the `ith` node in the tree and all other nodes.

**Example 1:**

![](https://assets.leetcode.com/uploads/2021/07/23/lc-sumdist1.jpg)

```
Input: n = 6, edges = [[0,1],[0,2],[2,3],[2,4],[2,5]]
Output: [8,12,6,10,10,10]
Explanation: The tree is shown above.
We can see that dist(0,1) + dist(0,2) + dist(0,3) + dist(0,4) + dist(0,5)
equals 1 + 1 + 2 + 2 + 2 = 8.
Hence, answer[0] = 8, and so on.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2021/07/23/lc-sumdist2.jpg)

```
Input: n = 1, edges = []
Output: [0]
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2021/07/23/lc-sumdist3.jpg)

```
Input: n = 2, edges = [[1,0]]
Output: [1,1]
```

**Constraints:**

- `1 <= n <= 3 * 104`
- `edges.length == n - 1`
- `edges[i].length == 2`
- `0 <= ai, bi < n`
- `ai != bi`
- The given input represents a valid tree.

## Hints

_No hints available._

## Similar Questions

- [在二叉树中分配硬币](https://leetcode.cn/problems/distribute-coins-in-binary-tree/) (Medium)
- [统计最高分的节点数目](https://leetcode.cn/problems/count-nodes-with-the-highest-score/) (Medium)
- [收集树中金币](https://leetcode.cn/problems/collect-coins-in-a-tree/) (Hard)
- [在树上执行操作以后得到的最大分数](https://leetcode.cn/problems/maximum-score-after-applying-operations-on-a-tree/) (Medium)
- [在带权树网络中统计可连接服务器对数目](https://leetcode.cn/problems/count-pairs-of-connectable-servers-in-a-weighted-tree-network/) (Medium)
- [标记所有节点需要的时间](https://leetcode.cn/problems/time-taken-to-mark-all-nodes/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def sumOfDistancesInTree(self, n: int, edges: list[list[int]]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> sumOfDistancesInTree(int n, vector<vector<int>>& edges) {
        
    }
};
```
