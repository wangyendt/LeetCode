---
id: "3446"
slug: "sort-matrix-by-diagonals"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","matrix","sorting"]
ac_rate: 85.23090391770629
likes: 41
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sort-matrix-by-diagonals/"
leetcode_com_url: "https://leetcode.com/problems/sort-matrix-by-diagonals/"
---

# 3446. 按对角线进行矩阵排序 / Sort Matrix by Diagonals

## 中文题目

给你一个大小为 `n x n` 的整数方阵 `grid`。返回一个经过如下调整的矩阵：

- **左下角三角形**（包括中间对角线）的对角线按 **非递增顺序** 排序。
- **右上角三角形** 的对角线按 **非递减顺序** 排序。

**示例 1：**

**输入：** grid = \[\[1,7,3\],\[9,8,2\],\[4,5,6\]\]

**输出：** \[\[8,2,3\],\[9,6,7\],\[4,5,1\]\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/12/29/4052example1drawio.png)

标有黑色箭头的对角线（左下角三角形）应按非递增顺序排序：

- `[1, 8, 6]` 变为 `[8, 6, 1]`。
- `[9, 5]` 和 `[4]` 保持不变。

标有蓝色箭头的对角线（右上角三角形）应按非递减顺序排序：

- `[7, 2]` 变为 `[2, 7]`。
- `[3]` 保持不变。

**示例 2：**

**输入：** grid = \[\[0,1\],\[1,2\]\]

**输出：** \[\[2,1\],\[1,0\]\]

**解释：**

![](https://assets.leetcode.com/uploads/2024/12/29/4052example2adrawio.png)

标有黑色箭头的对角线必须按非递增顺序排序，因此 `[0, 2]` 变为 `[2, 0]`。其他对角线已经符合要求。

**示例 3：**

**输入：** grid = \[\[1\]\]

**输出：** \[\[1\]\]

**解释：**

只有一个元素的对角线已经符合要求，因此无需修改。

**提示：**

- `grid.length == grid[i].length == n`
- `1 <= n <= 10`
- `-105 <= grid[i][j] <= 105`

## English Statement

You are given an `n x n` square matrix of integers `grid`. Return the matrix such that:

- The diagonals in the **bottom-left triangle** (including the middle diagonal) are sorted in **non-increasing order**.
- The diagonals in the **top-right triangle** are sorted in **non-decreasing order**.

**Example 1:**

**Input:** grid = \[\[1,7,3\],\[9,8,2\],\[4,5,6\]\]

**Output:** \[\[8,2,3\],\[9,6,7\],\[4,5,1\]\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/12/29/4052example1drawio.png)

The diagonals with a black arrow (bottom-left triangle) should be sorted in non-increasing order:

- `[1, 8, 6]` becomes `[8, 6, 1]`.
- `[9, 5]` and `[4]` remain unchanged.

The diagonals with a blue arrow (top-right triangle) should be sorted in non-decreasing order:

- `[7, 2]` becomes `[2, 7]`.
- `[3]` remains unchanged.

**Example 2:**

**Input:** grid = \[\[0,1\],\[1,2\]\]

**Output:** \[\[2,1\],\[1,0\]\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/12/29/4052example2adrawio.png)

The diagonals with a black arrow must be non-increasing, so `[0, 2]` is changed to `[2, 0]`. The other diagonals are already in the correct order.

**Example 3:**

**Input:** grid = \[\[1\]\]

**Output:** \[\[1\]\]

**Explanation:**

Diagonals with exactly one element are already in order, so no changes are needed.

**Constraints:**

- `grid.length == grid[i].length == n`
- `1 <= n <= 10`
- `-105 <= grid[i][j] <= 105`

## Hints

- Use a data structure to store all values in each diagonal.
- Sort and replace them in the matrix.

## Similar Questions

- [将矩阵按对角线排序](https://leetcode.cn/problems/sort-the-matrix-diagonally/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def sortMatrix(self, grid: List[List[int]]) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> sortMatrix(vector<vector<int>>& grid) {
        
    }
};
```
