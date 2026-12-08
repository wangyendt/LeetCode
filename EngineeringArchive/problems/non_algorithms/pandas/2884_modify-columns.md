---
id: "2884"
slug: "modify-columns"
difficulty: "Easy"
category: "pandas"
tags: []
ac_rate: 90.79016221873364
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/modify-columns/"
leetcode_com_url: "https://leetcode.com/problems/modify-columns/"
---

# 2884. 修改列 / Modify Columns

## 中文题目

```
DataFrame employees
+-------------+--------+
| Column Name | Type   |
+-------------+--------+
| name        | object |
| salary      | int    |
+-------------+--------+
```

一家公司决定增加员工的薪水。

编写一个解决方案，将每个员工的薪水乘以2来 **修改** `salary` 列。

返回结果格式如下示例所示。

**示例 1:**

```
输入：
DataFrame employees
+---------+--------+
| name    | salary |
+---------+--------+
| Jack    | 19666  |
| Piper   | 74754  |
| Mia     | 62509  |
| Ulysses | 54866  |
+---------+--------+
输出：
+---------+--------+
| name    | salary |
+---------+--------+
| Jack    | 39332  |
| Piper   | 149508 |
| Mia     | 125018 |
| Ulysses | 109732 |
+---------+--------+
解释：
每个人的薪水都被加倍。
```

## English Statement

```
DataFrame employees
+-------------+--------+
| Column Name | Type   |
+-------------+--------+
| name        | object |
| salary      | int    |
+-------------+--------+
```

A company intends to give its employees a pay rise.

Write a solution to **modify** the `salary` column by multiplying each salary by 2.

The result format is in the following example.

**Example 1:**

```
Input:
DataFrame employees
+---------+--------+
| name    | salary |
+---------+--------+
| Jack    | 19666  |
| Piper   | 74754  |
| Mia     | 62509  |
| Ulysses | 54866  |
+---------+--------+
Output:
+---------+--------+
| name    | salary |
+---------+--------+
| Jack    | 39332  |
| Piper   | 149508 |
| Mia     | 125018 |
| Ulysses | 109732 |
+---------+--------+
Explanation:
Every salary has been doubled.
```

## Hints

- Considering multiplying each salary value by 2, using a simple assignment operation. The calculation of the value is done column-wise.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
