---
id: "171"
slug: "excel-sheet-column-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","string"]
ac_rate: 71.99061296778541
likes: 446
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/excel-sheet-column-number/"
leetcode_com_url: "https://leetcode.com/problems/excel-sheet-column-number/"
---

# 171. Excel 表列序号 / Excel Sheet Column Number

## 中文题目

给你一个字符串 `columnTitle` ，表示 Excel 表格中的列名称。返回 *该列名称对应的列序号* 。

例如：

```
A -> 1
B -> 2
C -> 3
...
Z -> 26
AA -> 27
AB -> 28 
...
```

**示例 1:**

```
输入: columnTitle = "A"
输出: 1
```

**示例 2:**

```
输入: columnTitle = "AB"
输出: 28
```

**示例 3:**

```
输入: columnTitle = "ZY"
输出: 701
```

**提示：**

- `1 <= columnTitle.length <= 7`
- `columnTitle` 仅由大写英文组成
- `columnTitle` 在范围 `["A", "FXSHRXW"]` 内

## English Statement

Given a string `columnTitle` that represents the column title as appears in an Excel sheet, return *its corresponding column number*.

For example:

```
A -> 1
B -> 2
C -> 3
...
Z -> 26
AA -> 27
AB -> 28 
...
```

**Example 1:**

```
Input: columnTitle = "A"
Output: 1
```

**Example 2:**

```
Input: columnTitle = "AB"
Output: 28
```

**Example 3:**

```
Input: columnTitle = "ZY"
Output: 701
```

**Constraints:**

- `1 <= columnTitle.length <= 7`
- `columnTitle` consists only of uppercase English letters.
- `columnTitle` is in the range `["A", "FXSHRXW"]`.

## Hints

_No hints available._

## Similar Questions

- [Excel 表列名称](https://leetcode.cn/problems/excel-sheet-column-title/) (Easy)
- [Excel 表中某个范围内的单元格](https://leetcode.cn/problems/cells-in-a-range-on-an-excel-sheet/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int titleToNumber(string columnTitle) {
        
    }
};
```
