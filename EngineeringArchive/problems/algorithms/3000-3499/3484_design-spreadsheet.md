---
id: "3484"
slug: "design-spreadsheet"
difficulty: "Medium"
category: "Algorithms"
tags: ["design","array","hash-table","string","matrix"]
ac_rate: 68.71670941014007
likes: 20
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/design-spreadsheet/"
leetcode_com_url: "https://leetcode.com/problems/design-spreadsheet/"
---

# 3484. 设计电子表格 / Design Spreadsheet

## 中文题目

电子表格是一个网格，它有 26 列（从 `'A'` 到 `'Z'`）和指定数量的 `rows`。每个单元格可以存储一个 0 到 10<sup>5</sup> 之间的整数值。

请你实现一个 `Spreadsheet` 类：

- `Spreadsheet(int rows)` 初始化一个具有 26 列（从 `'A'` 到 `'Z'`）和指定行数的电子表格。所有单元格最初的值都为 0 。
- `void setCell(String cell, int value)` 设置指定单元格的值。单元格引用以 `"AX"` 的格式提供（例如，`"A1"`，`"B10"`），其中字母表示列（从 `'A'` 到 `'Z'`），数字表示从 **1** 开始的行号。
- `void resetCell(String cell)` 重置指定单元格的值为 0 。
- `int getValue(String formula)` 计算一个公式的值，格式为 `"=X+Y"`，其中 `X` 和 `Y` **要么** 是单元格引用，要么非负整数，返回计算的和。

**注意：** 如果 `getValue` 引用一个未通过 `setCell` 明确设置的单元格，则该单元格的值默认为 0 。

**示例 1：**

**输入：**  
 \["Spreadsheet", "getValue", "setCell", "getValue", "setCell", "getValue", "resetCell", "getValue"\]  
 \[\[3\], \["=5+7"\], \["A1", 10\], \["=A1+6"\], \["B2", 15\], \["=A1+B2"\], \["A1"\], \["=A1+B2"\]\]

**输出：**  
 \[null, 12, null, 16, null, 25, null, 15\]

**解释**

Spreadsheet spreadsheet = new Spreadsheet(3); // 初始化一个具有 3 行和 26 列的电子表格  
 spreadsheet.getValue("=5+7"); // 返回 12 (5+7)  
 spreadsheet.setCell("A1", 10); // 设置 A1 为 10  
 spreadsheet.getValue("=A1+6"); // 返回 16 (10+6)  
 spreadsheet.setCell("B2", 15); // 设置 B2 为 15  
 spreadsheet.getValue("=A1+B2"); // 返回 25 (10+15)  
 spreadsheet.resetCell("A1"); // 重置 A1 为 0  
 spreadsheet.getValue("=A1+B2"); // 返回 15 (0+15)

**提示：**

- `1 <= rows <= 103`
- `0 <= value <= 105`
- 公式保证采用 `"=X+Y"` 格式，其中 `X` 和 `Y` 要么是有效的单元格引用，要么是小于等于 `105` 的 **非负** 整数。
- 每个单元格引用由一个大写字母 `'A'` 到 `'Z'` 和一个介于 `1` 和 `rows` 之间的行号组成。
- **总共** 最多会对 `setCell`、`resetCell` 和 `getValue` 调用 `104` 次。

## English Statement

A spreadsheet is a grid with 26 columns (labeled from `'A'` to `'Z'`) and a given number of `rows`. Each cell in the spreadsheet can hold an integer value between 0 and 10<sup>5</sup>.

Implement the `Spreadsheet` class:

- `Spreadsheet(int rows)` Initializes a spreadsheet with 26 columns (labeled `'A'` to `'Z'`) and the specified number of rows. All cells are initially set to 0.
- `void setCell(String cell, int value)` Sets the value of the specified `cell`. The cell reference is provided in the format `"AX"` (e.g., `"A1"`, `"B10"`), where the letter represents the column (from `'A'` to `'Z'`) and the number represents a **1-indexed** row.
- `void resetCell(String cell)` Resets the specified cell to 0.
- `int getValue(String formula)` Evaluates a formula of the form `"=X+Y"`, where `X` and `Y` are **either** cell references or non-negative integers, and returns the computed sum.

**Note:** If `getValue` references a cell that has not been explicitly set using `setCell`, its value is considered 0.

**Example 1:**

**Input:**  
 \["Spreadsheet", "getValue", "setCell", "getValue", "setCell", "getValue", "resetCell", "getValue"\]  
 \[\[3\], \["=5+7"\], \["A1", 10\], \["=A1+6"\], \["B2", 15\], \["=A1+B2"\], \["A1"\], \["=A1+B2"\]\]

**Output:**  
 \[null, 12, null, 16, null, 25, null, 15\]

**Explanation**

Spreadsheet spreadsheet = new Spreadsheet(3); // Initializes a spreadsheet with 3 rows and 26 columns  
 spreadsheet.getValue("=5+7"); // returns 12 (5+7)  
 spreadsheet.setCell("A1", 10); // sets A1 to 10  
 spreadsheet.getValue("=A1+6"); // returns 16 (10+6)  
 spreadsheet.setCell("B2", 15); // sets B2 to 15  
 spreadsheet.getValue("=A1+B2"); // returns 25 (10+15)  
 spreadsheet.resetCell("A1"); // resets A1 to 0  
 spreadsheet.getValue("=A1+B2"); // returns 15 (0+15)

**Constraints:**

- `1 <= rows <= 103`
- `0 <= value <= 105`
- The formula is always in the format `"=X+Y"`, where `X` and `Y` are either valid cell references or **non-negative** integers with values less than or equal to `105`.
- Each cell reference consists of a capital letter from `'A'` to `'Z'` followed by a row number between `1` and `rows`.
- At most `104` calls will be made in **total** to `setCell`, `resetCell`, and `getValue`.

## Hints

- Use a hashmap to represent the cells, where the key is the cell reference (e.g., `"A1"`) and the value is the integer stored in the cell.
- For `setCell`, simply assign the given value to the specified cell in the hashmap.
- For `resetCell`, set the value of the specified cell to `0` in the hashmap.
- For `getValue`, find the values of the operands from the hashmap and return their sum.

## Similar Questions

- [Excel 表列名称](https://leetcode.cn/problems/excel-sheet-column-title/) (Easy)

## Python3 Starter Code

```python
class Spreadsheet:

    def __init__(self, rows: int):
        

    def setCell(self, cell: str, value: int) -> None:
        

    def resetCell(self, cell: str) -> None:
        

    def getValue(self, formula: str) -> int:
        


# Your Spreadsheet object will be instantiated and called as such:
# obj = Spreadsheet(rows)
# obj.setCell(cell,value)
# obj.resetCell(cell)
# param_3 = obj.getValue(formula)
```

## C++ Starter Code

```cpp
class Spreadsheet {
public:
    Spreadsheet(int rows) {
        
    }
    
    void setCell(string cell, int value) {
        
    }
    
    void resetCell(string cell) {
        
    }
    
    int getValue(string formula) {
        
    }
};

/**
 * Your Spreadsheet object will be instantiated and called as such:
 * Spreadsheet* obj = new Spreadsheet(rows);
 * obj->setCell(cell,value);
 * obj->resetCell(cell);
 * int param_3 = obj->getValue(formula);
 */
```
