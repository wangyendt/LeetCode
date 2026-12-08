---
id: "3611"
slug: "find-overbooked-employees"
difficulty: "Medium"
category: "Database"
tags: ["database"]
ac_rate: 45.60446867934566
likes: 13
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-overbooked-employees/"
leetcode_com_url: "https://leetcode.com/problems/find-overbooked-employees/"
---

# 3611. 查找超预订员工 / Find Overbooked Employees

## 中文题目

表：`employees`

```
+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| employee_id   | int     |
| employee_name | varchar |
| department    | varchar |
+---------------+---------+
employee_id 是这张表的唯一主键。
每一行包含一个员工和他们部门的信息。
```

表：`meetings`

```
+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| meeting_id    | int     |
| employee_id   | int     |
| meeting_date  | date    |
| meeting_type  | varchar |
| duration_hours| decimal |
+---------------+---------+
meeting_id 是这张表的唯一主键。
每一行表示一位员工参加的会议。meeting_type 可以是 'Team'，'Client' 或 'Training'。
```

编写一个解决方案来查找会议密集型的员工 - 在任何给定周内，花费超过 `50%` 工作时间在会议上的员工。

- 假定一个标准工作周是 `40` **小时**
- 计算每位员工 **每周**（**周一至周日**）的 **总会议小时数**
- 员工如果每周会议时间超过 `20` 小时（`40` 小时工作时间的 `50%`），则被视为会议密集型。
- 统计每位员工有多少周是会议密集周
- **仅查找 至少** `2` 周会议密集的员工

返回结果表按会议密集周的数量降序排列，然后按员工姓名升序排列。结果格式如下所示。

**示例：**

**Input:**

employees 表：

```
+-------------+----------------+-------------+
| employee_id | employee_name  | department  |
+-------------+----------------+-------------+
| 1           | Alice Johnson  | Engineering |
| 2           | Bob Smith      | Marketing   |
| 3           | Carol Davis    | Sales       |
| 4           | David Wilson   | Engineering |
| 5           | Emma Brown     | HR          |
+-------------+----------------+-------------+
```

meetings 表：

```
+------------+-------------+--------------+--------------+----------------+
| meeting_id | employee_id | meeting_date | meeting_type | duration_hours |
+------------+-------------+--------------+--------------+----------------+
| 1          | 1           | 2023-06-05   | Team         | 8.0            |
| 2          | 1           | 2023-06-06   | Client       | 6.0            |
| 3          | 1           | 2023-06-07   | Training     | 7.0            |
| 4          | 1           | 2023-06-12   | Team         | 12.0           |
| 5          | 1           | 2023-06-13   | Client       | 9.0            |
| 6          | 2           | 2023-06-05   | Team         | 15.0           |
| 7          | 2           | 2023-06-06   | Client       | 8.0            |
| 8          | 2           | 2023-06-12   | Training     | 10.0           |
| 9          | 3           | 2023-06-05   | Team         | 4.0            |
| 10         | 3           | 2023-06-06   | Client       | 3.0            |
| 11         | 4           | 2023-06-05   | Team         | 25.0           |
| 12         | 4           | 2023-06-19   | Client       | 22.0           |
| 13         | 5           | 2023-06-05   | Training     | 2.0            |
+------------+-------------+--------------+--------------+----------------+
```

**输出：**

```
+-------------+----------------+-------------+---------------------+
| employee_id | employee_name  | department  | meeting_heavy_weeks |
+-------------+----------------+-------------+---------------------+
| 1           | Alice Johnson  | Engineering | 2                   |
| 4           | David Wilson   | Engineering | 2                   |
+-------------+----------------+-------------+---------------------+
```

**解释：**

- **Alice Johnson (employee\_id = 1):**

  - 6 月 5 日至 11 日（2023-06-05 至 2023-06-11）：8.0 + 6.0 + 7.0 = 21.0 小时（> 20 小时）
  - 6 月 12 日至 18 日（2023-06-12 至 2023-06-18）: 12.0 + 9.0 = 21.0 小时（> 20 小时）
  - 2 周会议密集
- **David Wilson (employee\_id = 4):**

  - 6 月 5 日至 11 日：25.0 小时（> 20 小时）
  - 6 月 19 日至 25 日：22.0 小时（> 20 小时）
  - 2 周会议密集
- **未包含的员工：**

  - Bob Smith（employee\_id = 2）：6 月 5 日至 11 日：15.0 + 8.0 = 23.0 小时（> 20），6 月 12 日至 18 日：10.0 小时（< 20）。只有 1 个会议密集周。
  - Carol Davis（employee\_id = 3）：6 月 5 日至 11 日：4.0 + 3.0 = 7.0 小时（< 20）。没有会议密集周。
  - Emma Brown（employee\_id = 5）：6 月 5 日至 11 日：2.0 小时（< 20）。没有会议密集周。

结果表按 meeting\_heavy\_weeks 降序排列，然后按员工姓名升序排列。

## English Statement

Table: `employees`

```
+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| employee_id   | int     |
| employee_name | varchar |
| department    | varchar |
+---------------+---------+
employee_id is the unique identifier for this table.
Each row contains information about an employee and their department.
```

Table: `meetings`

```
+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| meeting_id    | int     |
| employee_id   | int     |
| meeting_date  | date    |
| meeting_type  | varchar |
| duration_hours| decimal |
+---------------+---------+
meeting_id is the unique identifier for this table.
Each row represents a meeting attended by an employee. meeting_type can be 'Team', 'Client', or 'Training'.
```

Write a solution to find employees who are **meeting-heavy** - employees who spend more than `50%` of their working time in meetings during any given week.

- Assume a standard work week is `40` **hours**
- Calculate **total meeting hours** per employee **per week** (**Monday to Sunday**)
- An employee is meeting-heavy if their weekly meeting hours `>` `20` hours (`50%` of `40` hours)
- Count how many weeks each employee was meeting-heavy
- **Only include** employees who were meeting-heavy for **at least** `2` **weeks**

Return *the result table ordered by the number of meeting-heavy weeks in **descending** order, then by employee name in **ascending** order*.

The result format is in the following example.

**Example:**

**Input:**

employees table:

```
+-------------+----------------+-------------+
| employee_id | employee_name  | department  |
+-------------+----------------+-------------+
| 1           | Alice Johnson  | Engineering |
| 2           | Bob Smith      | Marketing   |
| 3           | Carol Davis    | Sales       |
| 4           | David Wilson   | Engineering |
| 5           | Emma Brown     | HR          |
+-------------+----------------+-------------+
```

meetings table:

```
+------------+-------------+--------------+--------------+----------------+
| meeting_id | employee_id | meeting_date | meeting_type | duration_hours |
+------------+-------------+--------------+--------------+----------------+
| 1          | 1           | 2023-06-05   | Team         | 8.0            |
| 2          | 1           | 2023-06-06   | Client       | 6.0            |
| 3          | 1           | 2023-06-07   | Training     | 7.0            |
| 4          | 1           | 2023-06-12   | Team         | 12.0           |
| 5          | 1           | 2023-06-13   | Client       | 9.0            |
| 6          | 2           | 2023-06-05   | Team         | 15.0           |
| 7          | 2           | 2023-06-06   | Client       | 8.0            |
| 8          | 2           | 2023-06-12   | Training     | 10.0           |
| 9          | 3           | 2023-06-05   | Team         | 4.0            |
| 10         | 3           | 2023-06-06   | Client       | 3.0            |
| 11         | 4           | 2023-06-05   | Team         | 25.0           |
| 12         | 4           | 2023-06-19   | Client       | 22.0           |
| 13         | 5           | 2023-06-05   | Training     | 2.0            |
+------------+-------------+--------------+--------------+----------------+
```

**Output:**

```
+-------------+----------------+-------------+---------------------+
| employee_id | employee_name  | department  | meeting_heavy_weeks |
+-------------+----------------+-------------+---------------------+
| 1           | Alice Johnson  | Engineering | 2                   |
| 4           | David Wilson   | Engineering | 2                   |
+-------------+----------------+-------------+---------------------+
```

**Explanation:**

- **Alice Johnson (employee\_id = 1):**

  - Week of June 5-11 (2023-06-05 to 2023-06-11): 8.0 + 6.0 + 7.0 = 21.0 hours (> 20 hours)
  - Week of June 12-18 (2023-06-12 to 2023-06-18): 12.0 + 9.0 = 21.0 hours (> 20 hours)
  - Meeting-heavy for 2 weeks
- **David Wilson (employee\_id = 4):**

  - Week of June 5-11: 25.0 hours (> 20 hours)
  - Week of June 19-25: 22.0 hours (> 20 hours)
  - Meeting-heavy for 2 weeks
- **Employees not included:**

  - Bob Smith (employee\_id = 2): Week of June 5-11: 15.0 + 8.0 = 23.0 hours (> 20), Week of June 12-18: 10.0 hours (< 20). Only 1 meeting-heavy week
  - Carol Davis (employee\_id = 3): Week of June 5-11: 4.0 + 3.0 = 7.0 hours (< 20). No meeting-heavy weeks
  - Emma Brown (employee\_id = 5): Week of June 5-11: 2.0 hours (< 20). No meeting-heavy weeks

The result table is ordered by meeting\_heavy\_weeks in descending order, then by employee name in ascending order.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
