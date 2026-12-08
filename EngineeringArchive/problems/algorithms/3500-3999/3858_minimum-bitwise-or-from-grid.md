---
id: "3858"
slug: "minimum-bitwise-or-from-grid"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 50.89804543053354
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-bitwise-or-from-grid/"
leetcode_com_url: "https://leetcode.com/problems/minimum-bitwise-or-from-grid/"
---

# 3858. 按位或的最小值 / Minimum Bitwise OR From Grid

## 中文题目

给你一个大小为 `m x n` 的二维整数数组 `grid`。

你必须从 `grid` 的每一行中 **选择恰好一个整数**。

返回一个整数，表示从每行中选出的整数的 **按位或**（bitwise OR）的 **最小可能值**。

**示例 1：**

**输入：** grid = \[\[1,5\],\[2,4\]\]

**输出：** 3

**解释：**

- 从第一行选择 1，从第二行选择 2。
- `1 | 2 = 3`​​​​​​​，这是最小可能值。

**示例 2：**

**输入：** grid = \[\[3,5\],\[6,4\]\]

**输出：** 5

**解释：**

- 从第一行选择 5，从第二行选择 4。
- `5 | 4 = 5`​​​​​​​，这是最小可能值。

**示例 3：**

**输入：** grid = \[\[7,9,8\]\]

**输出：** 7

**解释：**

- 选择 7 即可得到最小按位或值。

**提示：**

- `1 <= m == grid.length <= 105`
- `1 <= n == grid[i].length <= 105`
- `m * n <= 105`
- `1 <= grid[i][j] <= 105​​​​​​​`

## English Statement

You are given a 2D integer array `grid` of size `m x n`.

You must select **exactly one** integer from each row of the grid.

Return an integer denoting the **minimum possible bitwise OR** of the selected integers from each row.

**Example 1:**

**Input:** grid = \[\[1,5\],\[2,4\]\]

**Output:** 3

**Explanation:**

- Choose 1 from the first row and 2 from the second row.
- The bitwise OR of `1 | 2 = 3`​​​​​​​, which is the minimum possible.

**Example 2:**

**Input:** grid = \[\[3,5\],\[6,4\]\]

**Output:** 5

**Explanation:**

- Choose 5 from the first row and 4 from the second row.
- The bitwise OR of `5 | 4 = 5`​​​​​​​, which is the minimum possible.

**Example 3:**

**Input:** grid = \[\[7,9,8\]\]

**Output:** 7

**Explanation:**

- Choosing 7 gives the minimum bitwise OR.

**Constraints:**

- `1 <= m == grid.length <= 105`
- `1 <= n == grid[i].length <= 105`
- `m * n <= 105`
- `1 <= grid[i][j] <= 105​​​​​​​`

## Hints

- Solve greedily, bit by bit from the most significant to the least significant
- For a bit, check whether it is possible to exclude it from the OR by choosing, in every row, at least one number with that bit unset
- Accumulate all bits that cannot be excluded; the final value is the minimum possible bitwise OR

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumOR(self, grid: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumOR(vector<vector<int>>& grid) {
        
    }
};
```
