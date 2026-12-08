---
id: "3160"
slug: "find-the-number-of-distinct-colors-among-the-balls"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","simulation"]
ac_rate: 41.29161210283272
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-number-of-distinct-colors-among-the-balls/"
leetcode_com_url: "https://leetcode.com/problems/find-the-number-of-distinct-colors-among-the-balls/"
---

# 3160. 所有球里面不同颜色的数目 / Find the Number of Distinct Colors Among the Balls

## 中文题目

给你一个整数 `limit` 和一个大小为 `n x 2` 的二维数组 `queries` 。

总共有 `limit + 1` 个球，每个球的编号为 `[0, limit]` 中一个 **互不相同** 的数字。一开始，所有球都没有颜色。`queries` 中每次操作的格式为 `[x, y]` ，你需要将球 `x` 染上颜色 `y` 。每次操作之后，你需要求出所有球颜色的数目。

请你返回一个长度为 `n` 的数组 `result` ，其中 `result[i]` 是第 `i` 次操作以后颜色的数目。

**注意** ，没有染色的球不算作一种颜色。

**示例 1：**

**输入：**limit = 4, queries = \[\[1,4\],\[2,5\],\[1,3\],\[3,4\]\]

**输出：**\[1,2,2,3\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/04/17/ezgifcom-crop.gif)

- 操作 0 后，球 1 颜色为 4 。
- 操作 1 后，球 1 颜色为 4 ，球 2 颜色为 5 。
- 操作 2 后，球 1 颜色为 3 ，球 2 颜色为 5 。
- 操作 3 后，球 1 颜色为 3 ，球 2 颜色为 5 ，球 3 颜色为 4 。

**示例 2：**

**输入：**limit = 4, queries = \[\[0,1\],\[1,2\],\[2,2\],\[3,4\],\[4,5\]\]

**输出：**\[1,2,2,3,4\]

**解释：**

**![](https://assets.leetcode.com/uploads/2024/04/17/ezgifcom-crop2.gif)**

- 操作 0 后，球 0 颜色为 1 。
- 操作 1 后，球 0 颜色为 1 ，球 1 颜色为 2 。
- 操作 2 后，球 0 颜色为 1 ，球 1 和 2 颜色为 2 。
- 操作 3 后，球 0 颜色为 1 ，球 1 和 2 颜色为 2 ，球 3 颜色为 4 。
- 操作 4 后，球 0 颜色为 1 ，球 1 和 2 颜色为 2 ，球 3 颜色为 4 ，球 4 颜色为 5 。

**提示：**

- `1 <= limit <= 109`
- `1 <= n == queries.length <= 105`
- `queries[i].length == 2`
- `0 <= queries[i][0] <= limit`
- `1 <= queries[i][1] <= 109`

## English Statement

You are given an integer `limit` and a 2D array `queries` of size `n x 2`.

There are `limit + 1` balls with **distinct** labels in the range `[0, limit]`. Initially, all balls are uncolored. For every query in `queries` that is of the form `[x, y]`, you mark ball `x` with the color `y`. After each query, you need to find the number of colors among the balls.

Return an array `result` of length `n`, where `result[i]` denotes the number of colors *after* `ith` query.

**Note** that when answering a query, lack of a color *will not* be considered as a color.

**Example 1:**

**Input:** limit = 4, queries = \[\[1,4\],\[2,5\],\[1,3\],\[3,4\]\]

**Output:** \[1,2,2,3\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/04/17/ezgifcom-crop.gif)

- After query 0, ball 1 has color 4.
- After query 1, ball 1 has color 4, and ball 2 has color 5.
- After query 2, ball 1 has color 3, and ball 2 has color 5.
- After query 3, ball 1 has color 3, ball 2 has color 5, and ball 3 has color 4.

**Example 2:**

**Input:** limit = 4, queries = \[\[0,1\],\[1,2\],\[2,2\],\[3,4\],\[4,5\]\]

**Output:** \[1,2,2,3,4\]

**Explanation:**

**![](https://assets.leetcode.com/uploads/2024/04/17/ezgifcom-crop2.gif)**

- After query 0, ball 0 has color 1.
- After query 1, ball 0 has color 1, and ball 1 has color 2.
- After query 2, ball 0 has color 1, and balls 1 and 2 have color 2.
- After query 3, ball 0 has color 1, balls 1 and 2 have color 2, and ball 3 has color 4.
- After query 4, ball 0 has color 1, balls 1 and 2 have color 2, ball 3 has color 4, and ball 4 has color 5.

**Constraints:**

- `1 <= limit <= 109`
- `1 <= n == queries.length <= 105`
- `queries[i].length == 2`
- `0 <= queries[i][0] <= limit`
- `1 <= queries[i][1] <= 109`

## Hints

- Use two HashMaps to maintain the color of each ball and the set of balls with each color.

## Similar Questions

- [盒子中小球的最大数量](https://leetcode.cn/problems/maximum-number-of-balls-in-a-box/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def queryResults(self, limit: int, queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> queryResults(int limit, vector<vector<int>>& queries) {
        
    }
};
```
