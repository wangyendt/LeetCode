---
id: "3212"
slug: "count-submatrices-with-equal-frequency-of-x-and-y"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","matrix","prefix-sum"]
ac_rate: 64.83251039039466
likes: 34
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-submatrices-with-equal-frequency-of-x-and-y/"
leetcode_com_url: "https://leetcode.com/problems/count-submatrices-with-equal-frequency-of-x-and-y/"
---

# 3212. 统计 X 和 Y 频数相等的子矩阵数量 / Count Submatrices With Equal Frequency of X and Y

## 中文题目

给你一个二维字符矩阵 `grid`，其中 `grid[i][j]` 可能是 `'X'`、`'Y'` 或 `'.'`，返回满足以下条件的子矩阵数量：

- 包含 `grid[0][0]`
- `'X'` 和 `'Y'` 的频数相等。
- 至少包含一个 `'X'`。

**示例 1：**

**输入：** grid = \[\["X","Y","."\],\["Y",".","."\]\]

**输出：** 3

**解释：**

**![](https://assets.leetcode.com/uploads/2024/06/07/examplems.png)**

**示例 2：**

**输入：** grid = \[\["X","X"\],\["X","Y"\]\]

**输出：** 0

**解释：**

不存在满足 `'X'` 和 `'Y'` 频数相等的子矩阵。

**示例 3：**

**输入：** grid = \[\[".","."\],\[".","."\]\]

**输出：** 0

**解释：**

不存在满足至少包含一个 `'X'` 的子矩阵。

**提示：**

- `1 <= grid.length, grid[i].length <= 1000`
- `grid[i][j]` 可能是 `'X'`、`'Y'` 或 `'.'`.

## English Statement

Given a 2D character matrix `grid`, where `grid[i][j]` is either `'X'`, `'Y'`, or `'.'`, return the number of submatrices that contain:

- `grid[0][0]`
- an **equal** frequency of `'X'` and `'Y'`.
- **at least** one `'X'`.

**Example 1:**

**Input:** grid = \[\["X","Y","."\],\["Y",".","."\]\]

**Output:** 3

**Explanation:**

**![](https://assets.leetcode.com/uploads/2024/06/07/examplems.png)**

**Example 2:**

**Input:** grid = \[\["X","X"\],\["X","Y"\]\]

**Output:** 0

**Explanation:**

No submatrix has an equal frequency of `'X'` and `'Y'`.

**Example 3:**

**Input:** grid = \[\[".","."\],\[".","."\]\]

**Output:** 0

**Explanation:**

No submatrix has at least one `'X'`.

**Constraints:**

- `1 <= grid.length, grid[i].length <= 1000`
- `grid[i][j]` is either `'X'`, `'Y'`, or `'.'`.

## Hints

- Replace `’X’` with 1, `’Y’` with -1 and `’.’` with 0.
- You need to find how many submatrices `grid[0..x][0..y]` have a sum of 0 and at least one `’X’`.
- Use prefix sum to calculate submatrices sum.

## Similar Questions

- [最大相等频率](https://leetcode.cn/problems/maximum-equal-frequency/) (Hard)
- [统计全 1 子矩形](https://leetcode.cn/problems/count-submatrices-with-all-ones/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def numberOfSubmatrices(self, grid: List[List[str]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfSubmatrices(vector<vector<char>>& grid) {
        
    }
};
```
