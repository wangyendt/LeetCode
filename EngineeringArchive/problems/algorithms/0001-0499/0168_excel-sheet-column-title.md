---
id: "168"
slug: "excel-sheet-column-title"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","string"]
ac_rate: 46.31112984822934
likes: 758
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/excel-sheet-column-title/"
leetcode_com_url: "https://leetcode.com/problems/excel-sheet-column-title/"
---

# 168. Excel 表列名称 / Excel Sheet Column Title

## 中文题目

给你一个整数 `columnNumber` ，返回它在 Excel 表中相对应的列名称。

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

**示例 1：**

```
输入：columnNumber = 1
输出："A"
```

**示例 2：**

```
输入：columnNumber = 28
输出："AB"
```

**示例 3：**

```
输入：columnNumber = 701
输出："ZY"
```

**示例 4：**

```
输入：columnNumber = 2147483647
输出："FXSHRXW"
```

**提示：**

- `1 <= columnNumber <= 231 - 1`

## English Statement

Given an integer `columnNumber`, return *its corresponding column title as it appears in an Excel sheet*.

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
Input: columnNumber = 1
Output: "A"
```

**Example 2:**

```
Input: columnNumber = 28
Output: "AB"
```

**Example 3:**

```
Input: columnNumber = 701
Output: "ZY"
```

**Constraints:**

- `1 <= columnNumber <= 231 - 1`

## Hints

_No hints available._

## Similar Questions

- [Excel 表列序号](https://leetcode.cn/problems/excel-sheet-column-number/) (Easy)
- [Excel 表中某个范围内的单元格](https://leetcode.cn/problems/cells-in-a-range-on-an-excel-sheet/) (Easy)
- [设计电子表格](https://leetcode.cn/problems/design-spreadsheet/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string convertToTitle(int columnNumber) {
        
    }
};
```
