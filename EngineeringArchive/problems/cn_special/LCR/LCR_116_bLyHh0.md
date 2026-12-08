---
id: "LCR 116"
slug: "bLyHh0"
difficulty: "Medium"
category: "Algorithms"
tags: ["depth-first-search","breadth-first-search","union-find","graph"]
ac_rate: 66.77075715951538
likes: 69
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/bLyHh0/"
leetcode_com_url: "https://leetcode.com/problems/bLyHh0/"
---

# LCR 116. 省份数量

## 中文题目

有 `n` 个城市，其中一些彼此相连，另一些没有相连。如果城市 `a` 与城市 `b` 直接相连，且城市 `b` 与城市 `c` 直接相连，那么城市 `a` 与城市 `c` 间接相连。

**省份** 是一组直接或间接相连的城市，组内不含其他没有相连的城市。

给你一个 `n x n` 的矩阵 `isConnected` ，其中 `isConnected[i][j] = 1` 表示第 `i` 个城市和第 `j` 个城市直接相连，而 `isConnected[i][j] = 0` 表示二者不直接相连。

返回矩阵中 **省份** 的数量。

**示例 1：**

![](https://assets.leetcode.com/uploads/2020/12/24/graph1.jpg)

```
输入：isConnected = [[1,1,0],[1,1,0],[0,0,1]]
输出：2
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2020/12/24/graph2.jpg)

```
输入：isConnected = [[1,0,0],[0,1,0],[0,0,1]]
输出：3
```

**提示：**

- `1 <= n <= 200`
- `n == isConnected.length`
- `n == isConnected[i].length`
- `isConnected[i][j]` 为 `1` 或 `0`
- `isConnected[i][i] == 1`
- `isConnected[i][j] == isConnected[j][i]`

注意：本题与主站 547 题相同： [https://leetcode.cn/problems/number-of-provinces/](https://leetcode.cn/problems/number-of-provinces/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findCircleNum(vector<vector<int>>& isConnected) {

    }
};
```
