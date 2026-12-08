---
id: "3537"
slug: "fill-a-special-grid"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","divide-and-conquer","matrix"]
ac_rate: 75.24774774774775
likes: 14
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/fill-a-special-grid/"
leetcode_com_url: "https://leetcode.com/problems/fill-a-special-grid/"
---

# 3537. 填充特殊网格 / Fill a Special Grid

## 中文题目

给你一个非负整数 `N`，表示一个 `2N x 2N` 的网格。你需要用从 0 到 `22N - 1` 的整数填充网格，使其成为一个 **特殊** 网格。一个网格当且仅当满足以下 **所有** 条件时，才能称之为 **特殊** 网格：

- 右上角象限中的所有数字都小于右下角象限中的所有数字。
- 右下角象限中的所有数字都小于左下角象限中的所有数字。
- 左下角象限中的所有数字都小于左上角象限中的所有数字。
- 每个象限也都是一个特殊网格。

返回一个 `2N x 2N` 的特殊网格。

**注意：**任何 1x1 的网格都是特殊网格。

**示例 1：**

**输入：** N = 0

**输出：** \[\[0\]\]

**解释：**

唯一可以放置的数字是 0，并且网格中只有一个位置。

**示例 2：**

**输入：** N = 1

**输出：** \[\[3,0\],\[2,1\]\]

**解释：**

每个象限的数字如下：

- 右上角：0
- 右下角：1
- 左下角：2
- 左上角：3

由于 `0 < 1 < 2 < 3`，该网格满足给定的约束条件。

**示例 3：**

**输入：** N = 2

**输出：** \[\[15,12,3,0\],\[14,13,2,1\],\[11,8,7,4\],\[10,9,6,5\]\]

**解释：**

![](https://pic.leetcode.cn/1746289512-jpANZH-4123example3p1drawio.png)

每个象限的数字如下：

- 右上角：3, 0, 2, 1
- 右下角：7, 4, 6, 5
- 左下角：11, 8, 10, 9
- 左上角：15, 12, 14, 13
- `max(3, 0, 2, 1) < min(7, 4, 6, 5)`
- `max(7, 4, 6, 5) < min(11, 8, 10, 9)`
- `max(11, 8, 10, 9) < min(15, 12, 14, 13)`

这满足前三个要求。此外，每个象限也是一个特殊网格。因此，这是一个特殊网格。

**提示：**

- `0 <= N <= 10`

## English Statement

You are given a non-negative integer `n` representing a `2n x 2n` grid. You must fill the grid with integers from 0 to `22n - 1` to make it **special**. A grid is **special** if it satisfies **all** the following conditions:

- All numbers in the top-right quadrant are smaller than those in the bottom-right quadrant.
- All numbers in the bottom-right quadrant are smaller than those in the bottom-left quadrant.
- All numbers in the bottom-left quadrant are smaller than those in the top-left quadrant.
- Each of its quadrants is also a special grid.

Return the **special** `2n x 2n` grid.

**Note**: Any 1x1 grid is special.

**Example 1:**

**Input:** n = 0

**Output:** \[\[0\]\]

**Explanation:**

The only number that can be placed is 0, and there is only one possible position in the grid.

**Example 2:**

**Input:** n = 1

**Output:** \[\[3,0\],\[2,1\]\]

**Explanation:**

The numbers in each quadrant are:

- Top-right: 0
- Bottom-right: 1
- Bottom-left: 2
- Top-left: 3

Since `0 < 1 < 2 < 3`, this satisfies the given constraints.

**Example 3:**

**Input:** n = 2

**Output:** \[\[15,12,3,0\],\[14,13,2,1\],\[11,8,7,4\],\[10,9,6,5\]\]

**Explanation:**

![](https://assets.leetcode.com/uploads/2025/03/05/4123example3p1drawio.png)

The numbers in each quadrant are:

- Top-right: 3, 0, 2, 1
- Bottom-right: 7, 4, 6, 5
- Bottom-left: 11, 8, 10, 9
- Top-left: 15, 12, 14, 13
- `max(3, 0, 2, 1) < min(7, 4, 6, 5)`
- `max(7, 4, 6, 5) < min(11, 8, 10, 9)`
- `max(11, 8, 10, 9) < min(15, 12, 14, 13)`

This satisfies the first three requirements. Additionally, each quadrant is also a special grid. Thus, this is a special grid.

**Constraints:**

- `0 <= n <= 10`

## Hints

- Solve the problem recursively.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def specialGrid(self, n: int) -> List[List[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> specialGrid(int n) {
        
    }
};
```
