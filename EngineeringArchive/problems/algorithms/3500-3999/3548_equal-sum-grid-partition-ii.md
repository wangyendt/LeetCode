---
id: "3548"
slug: "equal-sum-grid-partition-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","enumeration","matrix","prefix-sum"]
ac_rate: 40.78066384918562
likes: 28
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/equal-sum-grid-partition-ii/"
leetcode_com_url: "https://leetcode.com/problems/equal-sum-grid-partition-ii/"
---

# 3548. 等和矩阵分割 II / Equal Sum Grid Partition II

## 中文题目

给你一个由正整数组成的 `m x n` 矩阵 `grid`。你的任务是判断是否可以通过 **一条水平或一条垂直分割线** 将矩阵分割成两部分，使得：

- 分割后形成的每个部分都是 **非空`  的 `**。
- 两个部分中所有元素的和 **相等** ，或者总共 **最多移除一个单元格** （从其中一个部分中）的情况下可以使它们相等。
- 如果移除某个单元格，剩余部分必须保持 **连通** 。

如果存在这样的分割，返回 `true`；否则，返回 `false`。

**注意：** 如果一个部分中的每个单元格都可以通过向上、向下、向左或向右移动到达同一部分中的其他单元格，则认为这一部分是 **连通** 的。

**示例 1：**

**输入：** grid = \[\[1,4\],\[2,3\]\]

**输出：** true

**解释：**

![](https://pic.leetcode.cn/1746840111-qowVBK-lc.jpeg)

- 在第 0 行和第 1 行之间进行水平分割，结果两部分的元素和为 `1 + 4 = 5` 和 `2 + 3 = 5`，相等。因此答案是 `true`。

**示例 2：**

**输入：** grid = \[\[1,2\],\[3,4\]\]

**输出：** true

**解释：**

![](https://pic.leetcode.cn/1746840111-gqGlwe-chatgpt-image-apr-1-2025-at-05_28_12-pm.png)

- 在第 0 列和第 1 列之间进行垂直分割，结果两部分的元素和为 `1 + 3 = 4` 和 `2 + 4 = 6`。
- 通过从右侧部分移除 `2` （`6 - 2 = 4`），两部分的元素和相等，并且两部分保持连通。因此答案是 `true`。

**示例 3：**

**输入：** grid = \[\[1,2,4\],\[2,3,5\]\]

**输出：** false

**解释：**

**![](https://pic.leetcode.cn/1746840111-NLKmla-chatgpt-image-apr-2-2025-at-02_50_29-am.png)**

- 在第 0 行和第 1 行之间进行水平分割，结果两部分的元素和为 `1 + 2 + 4 = 7` 和 `2 + 3 + 5 = 10`。
- 通过从底部部分移除 `3` （`10 - 3 = 7`），两部分的元素和相等，但底部部分不再连通（分裂为 `[2]` 和 `[5]`）。因此答案是 `false`。

**示例 4：**

**输入：** grid = \[\[4,1,8\],\[3,2,6\]\]

**输出：** false

**解释：**

不存在有效的分割，因此答案是 `false`。

**提示：**

- `1 <= m == grid.length <= 105`
- `1 <= n == grid[i].length <= 105`
- `2 <= m * n <= 105`
- `1 <= grid[i][j] <= 105`

## English Statement

You are given an `m x n` matrix `grid` of positive integers. Your task is to determine if it is possible to make **either one horizontal or one vertical cut** on the grid such that:

- Each of the two resulting sections formed by the cut is **non-empty**.
- The sum of elements in both sections is **equal**, or can be made equal by discounting **at most** one single cell in total (from either section).
- If a cell is discounted, the rest of the section must **remain connected**.

Return `true` if such a partition exists; otherwise, return `false`.

**Note:** A section is **connected** if every cell in it can be reached from any other cell by moving up, down, left, or right through other cells in the section.

**Example 1:**

**Input:** grid = \[\[1,4\],\[2,3\]\]

**Output:** true

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/03/30/lc.jpeg)

- A horizontal cut after the first row gives sums `1 + 4 = 5` and `2 + 3 = 5`, which are equal. Thus, the answer is `true`.

**Example 2:**

**Input:** grid = \[\[1,2\],\[3,4\]\]

**Output:** true

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/04/01/chatgpt-image-apr-1-2025-at-05_28_12-pm.png)

- A vertical cut after the first column gives sums `1 + 3 = 4` and `2 + 4 = 6`.
- By discounting 2 from the right section (`6 - 2 = 4`), both sections have equal sums and remain connected. Thus, the answer is `true`.

**Example 3:**

**Input:** grid = \[\[1,2,4\],\[2,3,5\]\]

**Output:** false

**Explanation:**

**![](https://assets.leetcode.com/uploads/2025/04/01/chatgpt-image-apr-2-2025-at-02_50_29-am.png)**

- A horizontal cut after the first row gives `1 + 2 + 4 = 7` and `2 + 3 + 5 = 10`.
- By discounting 3 from the bottom section (`10 - 3 = 7`), both sections have equal sums, but they do not remain connected as it splits the bottom section into two parts (`[2]` and `[5]`). Thus, the answer is `false`.

**Example 4:**

**Input:** grid = \[\[4,1,8\],\[3,2,6\]\]

**Output:** false

**Explanation:**

No valid cut exists, so the answer is `false`.

**Constraints:**

- `1 <= m == grid.length <= 105`
- `1 <= n == grid[i].length <= 105`
- `2 <= m * n <= 105`
- `1 <= grid[i][j] <= 105`

## Hints

- In a grid (or any subgrid), when can a section be disconnected? Can disconnected components occur if the section spans more than one row and more than one column?
- Handle single rows or single columns separately. For all other partitions, maintain the sums and value frequencies of each section to check whether removing at most one element from one section can make the two sums equal.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def canPartitionGrid(self, grid: List[List[int]]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canPartitionGrid(vector<vector<int>>& grid) {
        
    }
};
```
