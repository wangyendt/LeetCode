---
id: "2194"
slug: "cells-in-a-range-on-an-excel-sheet"
difficulty: "Easy"
category: "Algorithms"
tags: ["string"]
ac_rate: 84.28578017619114
likes: 32
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/cells-in-a-range-on-an-excel-sheet/"
leetcode_com_url: "https://leetcode.com/problems/cells-in-a-range-on-an-excel-sheet/"
---

# 2194. Excel 表中某个范围内的单元格 / Cells in a Range on an Excel Sheet

## 中文题目

Excel 表中的一个单元格 `(r, c)` 会以字符串 `"<col><row>"` 的形式进行表示，其中：

- `<col>` 即单元格的列号 `c` 。用英文字母表中的 **字母** 标识。

  - 例如，第 `1` 列用 `'A'` 表示，第 `2` 列用 `'B'` 表示，第 `3` 列用 `'C'` 表示，以此类推。
- `<row>` 即单元格的行号 `r` 。第 `r` 行就用 **整数** `r` 标识。

给你一个格式为 `"<col1><row1>:<col2><row2>"` 的字符串 `s` ，其中 `<col1>` 表示 `c1` 列，`<row1>` 表示 `r1` 行，`<col2>` 表示 `c2` 列，`<row2>` 表示 `r2` 行，并满足 `r1 <= r2` 且 `c1 <= c2` 。

找出所有满足 `r1 <= x <= r2` 且 `c1 <= y <= c2` 的单元格，并以列表形式返回。单元格应该按前面描述的格式用 **字符串** 表示，并以 **非递减** 顺序排列（先按列排，再按行排）。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/02/08/ex1drawio.png)

```
输入：s = "K1:L2"
输出：["K1","K2","L1","L2"]
解释：
上图显示了列表中应该出现的单元格。
红色箭头指示单元格的出现顺序。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/02/09/exam2drawio.png)

```
输入：s = "A1:F1"
输出：["A1","B1","C1","D1","E1","F1"]
解释：
上图显示了列表中应该出现的单元格。 
红色箭头指示单元格的出现顺序。
```

**提示：**

- `s.length == 5`
- `'A' <= s[0] <= s[3] <= 'Z'`
- `'1' <= s[1] <= s[4] <= '9'`
- `s` 由大写英文字母、数字、和 `':'` 组成

## English Statement

A cell `(r, c)` of an excel sheet is represented as a string `"<col><row>"` where:

- `<col>` denotes the column number `c` of the cell. It is represented by **alphabetical letters**.

  - For example, the `1st` column is denoted by `'A'`, the `2nd` by `'B'`, the `3rd` by `'C'`, and so on.
- `<row>` is the row number `r` of the cell. The `rth` row is represented by the **integer** `r`.

You are given a string `s` in the format `"<col1><row1>:<col2><row2>"`, where `<col1>` represents the column `c1`, `<row1>` represents the row `r1`, `<col2>` represents the column `c2`, and `<row2>` represents the row `r2`, such that `r1 <= r2` and `c1 <= c2`.

Return *the **list of cells*** `(x, y)` *such that* `r1 <= x <= r2` *and* `c1 <= y <= c2`. The cells should be represented as **strings** in the format mentioned above and be sorted in **non-decreasing** order first by columns and then by rows.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/02/08/ex1drawio.png)

```
Input: s = "K1:L2"
Output: ["K1","K2","L1","L2"]
Explanation:
The above diagram shows the cells which should be present in the list.
The red arrows denote the order in which the cells should be presented.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/02/09/exam2drawio.png)

```
Input: s = "A1:F1"
Output: ["A1","B1","C1","D1","E1","F1"]
Explanation:
The above diagram shows the cells which should be present in the list.
The red arrow denotes the order in which the cells should be presented.
```

**Constraints:**

- `s.length == 5`
- `'A' <= s[0] <= s[3] <= 'Z'`
- `'1' <= s[1] <= s[4] <= '9'`
- `s` consists of uppercase English letters, digits and `':'`.

## Hints

- From the given string, find the corresponding rows and columns.
- Iterate through the columns in ascending order and for each column, iterate through the rows in ascending order to obtain the required cells in sorted order.

## Similar Questions

- [Excel 表列名称](https://leetcode.cn/problems/excel-sheet-column-title/) (Easy)
- [Excel 表列序号](https://leetcode.cn/problems/excel-sheet-column-number/) (Easy)
- [距离顺序排列矩阵单元格](https://leetcode.cn/problems/matrix-cells-in-distance-order/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def cellsInRange(self, s: str) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> cellsInRange(string s) {
        
    }
};
```
