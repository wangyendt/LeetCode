---
id: "3580"
slug: "find-consistently-improving-employees"
difficulty: "Medium"
category: "Database"
tags: ["database"]
ac_rate: 55.02063273727648
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-consistently-improving-employees/"
leetcode_com_url: "https://leetcode.com/problems/find-consistently-improving-employees/"
---

# 3580. 寻找持续进步的员工 / Find Consistently Improving Employees

## 中文题目

表：`employees`

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| employee_id | int     |
| name        | varchar |
+-------------+---------+
employee_id 是这张表的唯一主键。
每一行包含一名员工的信息。
```

表：`performance_reviews`

```
+-------------+------+
| Column Name | Type |
+-------------+------+
| review_id   | int  |
| employee_id | int  |
| review_date | date |
| rating      | int  |
+-------------+------+
review_id 是这张表的唯一主键。
每一行表示一名员工的绩效评估。评分在 1-5 的范围内，5分代表优秀，1分代表较差。
```

编写一个解决方案，以找到在过去三次评估中持续提高绩效的员工。

- 员工 **至少需要** `3` **次评估** 才能被考虑
- 员工过去的 `3` 次评估，评分必须 **严格递增**（每次评价都比上一次好）
- 根据 `review_date` 为每位员工分析最近的 `3` 次评估
- **进步分数** 为最后 `3` 次评估中最后一次评分与最早一次评分之间的差值

返回结果表以 **进步分数 降序** 排序，然后以 **名字** **升序** 排序。

结果格式如下所示。

**示例：**

**输入：**

employees 表：

```
+-------------+----------------+
| employee_id | name           |
+-------------+----------------+
| 1           | Alice Johnson  |
| 2           | Bob Smith      |
| 3           | Carol Davis    |
| 4           | David Wilson   |
| 5           | Emma Brown     |
+-------------+----------------+
```

performance\_reviews 表：

```
+-----------+-------------+-------------+--------+
| review_id | employee_id | review_date | rating |
+-----------+-------------+-------------+--------+
| 1         | 1           | 2023-01-15  | 2      |
| 2         | 1           | 2023-04-15  | 3      |
| 3         | 1           | 2023-07-15  | 4      |
| 4         | 1           | 2023-10-15  | 5      |
| 5         | 2           | 2023-02-01  | 3      |
| 6         | 2           | 2023-05-01  | 2      |
| 7         | 2           | 2023-08-01  | 4      |
| 8         | 2           | 2023-11-01  | 5      |
| 9         | 3           | 2023-03-10  | 1      |
| 10        | 3           | 2023-06-10  | 2      |
| 11        | 3           | 2023-09-10  | 3      |
| 12        | 3           | 2023-12-10  | 4      |
| 13        | 4           | 2023-01-20  | 4      |
| 14        | 4           | 2023-04-20  | 4      |
| 15        | 4           | 2023-07-20  | 4      |
| 16        | 5           | 2023-02-15  | 3      |
| 17        | 5           | 2023-05-15  | 2      |
+-----------+-------------+-------------+--------+
```

**输出：**

```
+-------------+----------------+-------------------+
| employee_id | name           | improvement_score |
+-------------+----------------+-------------------+
| 2           | Bob Smith      | 3                 |
| 1           | Alice Johnson  | 2                 |
| 3           | Carol Davis    | 2                 |
+-------------+----------------+-------------------+
```

**解释：**

- **Alice Johnson (employee\_id = 1)：**

  - 有 4 次评估，分数：2, 3, 4, 5
  - 最后 3 次评估（按日期）：2023-04-15 (3), 2023-07-15 (4), 2023-10-15 (5)
  - 评分严格递增：3 → 4 → 5
  - 进步分数：5 - 3 = 2
- **Carol Davis (employee\_id = 3)：**

  - 有 4 次评估，分数：1, 2, 3, 4
  - 最后 3 次评估（按日期）：2023-06-10 (2)，2023-09-10 (3)，2023-12-10 (4)
  - 评分严格递增：2 → 3 → 4
  - 进步分数：4 - 2 = 2
- **Bob Smith (employee\_id = 2)：**

  - 有 4 次评估，分数：3，2，4，5
  - 最后 3 次评估（按日期）：2023-05-01 (2)，2023-08-01 (4)，2023-11-01 (5)
  - 评分严格递增：2 → 4 → 5
  - 进步分数：5 - 2 = 3
- **未包含的员工：**

  - David Wilson (employee\_id = 4)：之前 3 次评估都是 4 分（没有进步）
  - Emma Brown (employee\_id = 5)：只有 2 次评估（需要至少 3 次）

输出表以 improvement\_score 降序排序，然后以 name 升序排序。

## English Statement

Table: `employees`

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| employee_id | int     |
| name        | varchar |
+-------------+---------+
employee_id is the unique identifier for this table.
Each row contains information about an employee.
```

Table: `performance_reviews`

```
+-------------+------+
| Column Name | Type |
+-------------+------+
| review_id   | int  |
| employee_id | int  |
| review_date | date |
| rating      | int  |
+-------------+------+
review_id is the unique identifier for this table.
Each row represents a performance review for an employee. The rating is on a scale of 1-5 where 5 is excellent and 1 is poor.
```

Write a solution to find employees who have consistently improved their performance over **their last three reviews**.

- An employee must have **at least** `3` **review** to be considered
- The employee's **last** `3` **reviews** must show **strictly increasing ratings** (each review better than the previous)
- Use the most recent `3` reviews based on `review_date` for each employee
- Calculate the **improvement score** as the difference between the latest rating and the earliest rating among the last `3` reviews

Return *the result table ordered by **improvement score** in **descending** order, then by **name** in **ascending** order*.

The result format is in the following example.

**Example:**

**Input:**

employees table:

```
+-------------+----------------+
| employee_id | name           |
+-------------+----------------+
| 1           | Alice Johnson  |
| 2           | Bob Smith      |
| 3           | Carol Davis    |
| 4           | David Wilson   |
| 5           | Emma Brown     |
+-------------+----------------+
```

performance\_reviews table:

```
+-----------+-------------+-------------+--------+
| review_id | employee_id | review_date | rating |
+-----------+-------------+-------------+--------+
| 1         | 1           | 2023-01-15  | 2      |
| 2         | 1           | 2023-04-15  | 3      |
| 3         | 1           | 2023-07-15  | 4      |
| 4         | 1           | 2023-10-15  | 5      |
| 5         | 2           | 2023-02-01  | 3      |
| 6         | 2           | 2023-05-01  | 2      |
| 7         | 2           | 2023-08-01  | 4      |
| 8         | 2           | 2023-11-01  | 5      |
| 9         | 3           | 2023-03-10  | 1      |
| 10        | 3           | 2023-06-10  | 2      |
| 11        | 3           | 2023-09-10  | 3      |
| 12        | 3           | 2023-12-10  | 4      |
| 13        | 4           | 2023-01-20  | 4      |
| 14        | 4           | 2023-04-20  | 4      |
| 15        | 4           | 2023-07-20  | 4      |
| 16        | 5           | 2023-02-15  | 3      |
| 17        | 5           | 2023-05-15  | 2      |
+-----------+-------------+-------------+--------+
```

**Output:**

```
+-------------+----------------+-------------------+
| employee_id | name           | improvement_score |
+-------------+----------------+-------------------+
| 2           | Bob Smith      | 3                 |
| 1           | Alice Johnson  | 2                 |
| 3           | Carol Davis    | 2                 |
+-------------+----------------+-------------------+
```

**Explanation:**

- **Alice Johnson (employee\_id = 1):**

  - Has 4 reviews with ratings: 2, 3, 4, 5
  - Last 3 reviews (by date): 2023-04-15 (3), 2023-07-15 (4), 2023-10-15 (5)
  - Ratings are strictly increasing: 3 → 4 → 5
  - Improvement score: 5 - 3 = 2
- **Carol Davis (employee\_id = 3):**

  - Has 4 reviews with ratings: 1, 2, 3, 4
  - Last 3 reviews (by date): 2023-06-10 (2), 2023-09-10 (3), 2023-12-10 (4)
  - Ratings are strictly increasing: 2 → 3 → 4
  - Improvement score: 4 - 2 = 2
- **Bob Smith (employee\_id = 2):**

  - Has 4 reviews with ratings: 3, 2, 4, 5
  - Last 3 reviews (by date): 2023-05-01 (2), 2023-08-01 (4), 2023-11-01 (5)
  - Ratings are strictly increasing: 2 → 4 → 5
  - Improvement score: 5 - 2 = 3
- **Employees not included:**

  - David Wilson (employee\_id = 4): Last 3 reviews are all 4 (no improvement)
  - Emma Brown (employee\_id = 5): Only has 2 reviews (needs at least 3)

The output table is ordered by improvement\_score in descending order, then by name in ascending order.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
