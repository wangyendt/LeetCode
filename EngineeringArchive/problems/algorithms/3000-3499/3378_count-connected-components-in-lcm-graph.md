---
id: "3378"
slug: "count-connected-components-in-lcm-graph"
difficulty: "Hard"
category: "Algorithms"
tags: ["union-find","array","hash-table","math","greatest-common-divisor","number-theory","euclidean-algorithm","least-common-multiple"]
ac_rate: 41.962981003409645
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-connected-components-in-lcm-graph/"
leetcode_com_url: "https://leetcode.com/problems/count-connected-components-in-lcm-graph/"
---

# 3378. 统计最小公倍数图中的连通块数目 / Count Connected Components in LCM Graph

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个 **正** 整数 `threshold` 。

有一张 `n` 个节点的图，其中第 `i` 个节点的值为 `nums[i]` 。如果两个节点对应的值满足 `lcm(nums[i], nums[j]) <= threshold` ，那么这两个节点在图中有一条 **无向** 边连接。

请你返回这张图中 **连通块** 的数目。

一个 **连通块** 指的是一张图中的一个子图，子图中任意两个节点都存在路径相连，且子图中没有任何一个节点与子图以外的任何节点有边相连。

`lcm(a, b)` 的意思是 `a` 和 `b` 的 **最小公倍数** 。

**示例 1：**

**输入：**nums = \[2,4,8,3,9\], threshold = 5

**输出：**4

**解释：**

![](https://assets.leetcode.com/uploads/2024/10/31/example0.png)

四个连通块分别为 `(2, 4)` ，`(3)` ，`(8)` ，`(9)` 。

**示例 2：**

**输入：**nums = \[2,4,8,3,9,12\], threshold = 10

**输出：**2

**解释：**

![](https://assets.leetcode.com/uploads/2024/10/31/example1.png)

两个连通块分别为 `(2, 3, 4, 8, 9)` 和 `(12)` 。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `nums` 中所有元素互不相同。
- `1 <= threshold <= 2 * 105`

## English Statement

You are given an array of integers `nums` of size `n` and a **positive** integer `threshold`.

There is a graph consisting of `n` nodes with the `ith` node having a value of `nums[i]`. Two nodes `i` and `j` in the graph are connected via an **undirected** edge if `lcm(nums[i], nums[j]) <= threshold`.

Return the number of **connected components** in this graph.

A **connected component** is a subgraph of a graph in which there exists a path between any two vertices, and no vertex of the subgraph shares an edge with a vertex outside of the subgraph.

The term `lcm(a, b)` denotes the **least common multiple** of `a` and `b`.

**Example 1:**

**Input:** nums = \[2,4,8,3,9\], threshold = 5

**Output:** 4

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/10/31/example0.png)

The four connected components are `(2, 4)`, `(3)`, `(8)`, `(9)`.

**Example 2:**

**Input:** nums = \[2,4,8,3,9,12\], threshold = 10

**Output:** 2

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/10/31/example1.png)

The two connected components are `(2, 3, 4, 8, 9)`, and `(12)`.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- All elements of `nums` are unique.
- `1 <= threshold <= 2 * 105`

## Hints

- Use DSU
- Connect a number to all its multiples less than threshold

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countComponents(self, nums: List[int], threshold: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countComponents(vector<int>& nums, int threshold) {
        
    }
};
```
