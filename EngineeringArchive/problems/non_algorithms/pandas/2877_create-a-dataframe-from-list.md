---
id: "2877"
slug: "create-a-dataframe-from-list"
difficulty: "Easy"
category: "pandas"
tags: []
ac_rate: 77.06900377191036
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/create-a-dataframe-from-list/"
leetcode_com_url: "https://leetcode.com/problems/create-a-dataframe-from-list/"
---

# 2877. 从表中创建 DataFrame / Create a DataFrame from List

## 中文题目

编写一个解决方案，基于名为 `student_data` 的二维列表 **创建** 一个 DataFrame 。这个二维列表包含一些学生的 ID 和年龄信息。

DataFrame 应该有两列， `student_id` 和 `age`，并且与原始二维列表的顺序相同。

返回结果格式如下示例所示。

**示例 1：**

```
输入：
student_data:
[
  [1, 15],
  [2, 11],
  [3, 11],
  [4, 20]
]
输出：
+------------+-----+
| student_id | age |
+------------+-----+
| 1          | 15  |
| 2          | 11  |
| 3          | 11  |
| 4          | 20  |
+------------+-----+
解释：
基于 student_data 创建了一个 DataFrame，包含 student_id 和 age 两列。
```

## English Statement

Write a solution to **create** a DataFrame from a 2D list called `student_data`. This 2D list contains the IDs and ages of some students.

The DataFrame should have two columns, `student_id` and `age`, and be in the same order as the original 2D list.

The result format is in the following example.

**Example 1:**

```
Input:
student_data:
[
  [1, 15],
  [2, 11],
  [3, 11],
  [4, 20]
]
Output:
+------------+-----+
| student_id | age |
+------------+-----+
| 1          | 15  |
| 2          | 11  |
| 3          | 11  |
| 4          | 20  |
+------------+-----+
Explanation:
A DataFrame was created on top of student_data, with two columns named student_id and age.
```

## Hints

- Consider using a built-in function in pandas library and specifying the column names within it.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
