---
id: "2880"
slug: "select-data"
difficulty: "Easy"
category: "pandas"
tags: []
ac_rate: 73.46836709177295
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/select-data/"
leetcode_com_url: "https://leetcode.com/problems/select-data/"
---

# 2880. 数据选取 / Select Data

## 中文题目

```
DataFrame students
+-------------+--------+
| Column Name | Type   |
+-------------+--------+
| student_id  | int    |
| name        | object |
| age         | int    |
+-------------+--------+

```

编写一个解决方案，选择 `student_id = 101` 的学生的 name 和 age 并输出。

返回结果格式如下示例所示。

**示例 1:**

```
输入：
+------------+---------+-----+
| student_id | name    | age |
+------------+---------+-----+
| 101        | Ulysses | 13  |
| 53         | William | 10  |
| 128        | Henry   | 6   |
| 3          | Henry   | 11  |
+------------+---------+-----+
输出：
+---------+-----+
| name    | age | 
+---------+-----+
| Ulysses | 13  |
+---------+-----+
解释：
学生 Ulysses 的 student_id = 101，所以我们输出了他的 name 和 age。
```

## English Statement

```
DataFrame students
+-------------+--------+
| Column Name | Type   |
+-------------+--------+
| student_id  | int    |
| name        | object |
| age         | int    |
+-------------+--------+

```

Write a solution to select the name and age of the student with `student_id = 101`.

The result format is in the following example.

```
Example 1:
Input:
+------------+---------+-----+
| student_id | name    | age |
+------------+---------+-----+
| 101        | Ulysses | 13  |
| 53         | William | 10  |
| 128        | Henry   | 6   |
| 3          | Henry   | 11  |
+------------+---------+-----+
Output:
+---------+-----+
| name    | age | 
+---------+-----+
| Ulysses | 13  |
+---------+-----+
Explanation:
Student Ulysses has student_id = 101, we select the name and age.
```

## Hints

- Consider applying both row and column filtering to select the desired data.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
