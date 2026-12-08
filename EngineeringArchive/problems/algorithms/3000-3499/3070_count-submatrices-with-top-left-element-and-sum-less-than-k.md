---
id: "3070"
slug: "count-submatrices-with-top-left-element-and-sum-less-than-k"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","matrix","prefix-sum"]
ac_rate: 72.54983922829582
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-submatrices-with-top-left-element-and-sum-less-than-k/"
leetcode_com_url: "https://leetcode.com/problems/count-submatrices-with-top-left-element-and-sum-less-than-k/"
---

# 3070. 元素和小于等于 k 的子矩阵的数目 / Count Submatrices with Top-Left Element and Sum Less Than k

## 中文题目

给你一个下标从 **0** 开始的整数矩阵 `grid` 和一个整数 `k`。

返回包含 `grid` 左上角元素、元素和小于或等于 `k` 的 **子矩阵**的数目。

**示例 1：**

![](https://assets.leetcode.com/uploads/2024/01/01/example1.png)

```
输入：grid = [[7,6,3],[6,6,1]], k = 18
输出：4
解释：如上图所示，只有 4 个子矩阵满足：包含 grid 的左上角元素，并且元素和小于或等于 18 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2024/01/01/example21.png)

```
输入：grid = [[7,2,9],[1,5,0],[2,6,6]], k = 20
输出：6
解释：如上图所示，只有 6 个子矩阵满足：包含 grid 的左上角元素，并且元素和小于或等于 20 。
```

**提示：**

- ` m == grid.length  `
- `n == grid[i].length`
- ` 1 <= n, m <= 1000  `
- `0 <= grid[i][j] <= 1000`
- `1 <= k <= 109`

## English Statement

You are given a **0-indexed** integer matrix `grid` and an integer `k`.

Return *the **number** of submatrices that contain the top-left element of the* `grid`, *and have a sum less than or equal to* `k`.

**Example 1:**

![](https://assets.leetcode.com/uploads/2024/01/01/example1.png)

```
Input: grid = [[7,6,3],[6,6,1]], k = 18
Output: 4
Explanation: There are only 4 submatrices, shown in the image above, that contain the top-left element of grid, and have a sum less than or equal to 18.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2024/01/01/example21.png)

```
Input: grid = [[7,2,9],[1,5,0],[2,6,6]], k = 20
Output: 6
Explanation: There are only 6 submatrices, shown in the image above, that contain the top-left element of grid, and have a sum less than or equal to 20.
```

**Constraints:**

- ` m == grid.length  `
- `n == grid[i].length`
- ` 1 <= n, m <= 1000  `
- `0 <= grid[i][j] <= 1000`
- `1 <= k <= 109`

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countSubmatrices(self, grid: List[List[int]], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countSubmatrices(vector<vector<int>>& grid, int k) {
        
    }
};
```
