---
id: "LCR 118"
slug: "7LpjUW"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","union-find","graph"]
ac_rate: 69.91926847351512
likes: 65
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/7LpjUW/"
leetcode_com_url: "https://leetcode.com/problems/7LpjUW/"
---

# LCR 118. 冗余连接

## 中文题目

树可以看成是一个连通且 **无环** 的 **无向** 图。

给定往一棵 `n` 个节点 (节点值 `1～n`) 的树中添加一条边后的图。添加的边的两个顶点包含在 `1` 到 `n` 中间，且这条附加的边不属于树中已存在的边。图的信息记录于长度为 `n` 的二维数组 `edges` ，`edges[i] = [ai, bi]` 表示图中在 `ai` 和 `bi` 之间存在一条边。

请找出一条可以删去的边，删除后可使得剩余部分是一个有着 `n` 个节点的树。如果有多个答案，则返回数组 `edges` 中最后出现的边。

**示例 1：**

![](https://pic.leetcode.cn/1626676174-hOEVUL-image.png)

```
输入: edges = [[1,2],[1,3],[2,3]]
输出: [2,3]
```

**示例 2：**

![](https://pic.leetcode.cn/1626676179-kGxcmu-image.png)

```
输入: edges = [[1,2],[2,3],[3,4],[1,4],[1,5]]
输出: [1,4]
```

**提示:**

- `n == edges.length`
- `3 <= n <= 1000`
- `edges[i].length == 2`
- `1 <= ai < bi <= edges.length`
- `ai != bi`
- `edges` 中无重复元素
- 给定的图是连通的

注意：本题与主站 684 题相同： [https://leetcode.cn/problems/redundant-connection/](https://leetcode.cn/problems/redundant-connection/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findRedundantConnection(vector<vector<int>>& edges) {

    }
};
```
