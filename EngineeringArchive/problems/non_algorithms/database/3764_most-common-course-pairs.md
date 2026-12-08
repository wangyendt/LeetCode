---
id: "3764"
slug: "most-common-course-pairs"
difficulty: "Hard"
category: "Database"
tags: []
ac_rate: 56.396039603960396
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/most-common-course-pairs/"
leetcode_com_url: "https://leetcode.com/problems/most-common-course-pairs/"
---

# 3764. 最常见的课程组合 / Most Common Course Pairs

## 中文题目

表：`course_completions`

```
+-------------------+---------+
| Column Name       | Type    | 
+-------------------+---------+
| user_id           | int     |
| course_id         | int     |
| course_name       | varchar |
| completion_date   | date    |
| course_rating     | int     |
+-------------------+---------+
(user_id, course_id) 是此表中具有不同值的列的组合。
每一行代表一个用户完成的课程及其评分（1-5 分）。
```

编写一个解决方案，通过分析顶尖学生完成课程的序列来识别 **课程路径**：

- 只考虑 **顶尖学生**（完成 **至少** `5` **门课程且平均评分** `4` **分或以上** 的人）。
- 对每个顶尖学生，确定他们按时间顺序完成的 **课程序列**。
- 找出这些学生所学的所有 **连续课程对** （`课程 A → 课程 B`）。
- 返回课程对的频率，确定顶尖学生中最常见的课程路径。

返回结果表，按课程对频率 **降序** 排列，若频率相同则按第一课程名称和第二课程名称 **升序** 排列。

结果格式如下所示。

**示例：**

**输入：**

course\_completions 表：

```
+---------+-----------+------------------+-----------------+---------------+
| user_id | course_id | course_name      | completion_date | course_rating |
+---------+-----------+------------------+-----------------+---------------+
| 1       | 101       | Python Basics    | 2024-01-05      | 5             |
| 1       | 102       | SQL Fundamentals | 2024-02-10      | 4             |
| 1       | 103       | JavaScript       | 2024-03-15      | 5             |
| 1       | 104       | React Basics     | 2024-04-20      | 4             |
| 1       | 105       | Node.js          | 2024-05-25      | 5             |
| 1       | 106       | Docker           | 2024-06-30      | 4             |
| 2       | 101       | Python Basics    | 2024-01-08      | 4             |
| 2       | 104       | React Basics     | 2024-02-14      | 5             |
| 2       | 105       | Node.js          | 2024-03-20      | 4             |
| 2       | 106       | Docker           | 2024-04-25      | 5             |
| 2       | 107       | AWS Fundamentals | 2024-05-30      | 4             |
| 3       | 101       | Python Basics    | 2024-01-10      | 3             |
| 3       | 102       | SQL Fundamentals | 2024-02-12      | 3             |
| 3       | 103       | JavaScript       | 2024-03-18      | 3             |
| 3       | 104       | React Basics     | 2024-04-22      | 2             |
| 3       | 105       | Node.js          | 2024-05-28      | 3             |
| 4       | 101       | Python Basics    | 2024-01-12      | 5             |
| 4       | 108       | Data Science     | 2024-02-16      | 5             |
| 4       | 109       | Machine Learning | 2024-03-22      | 5             |
+---------+-----------+------------------+-----------------+---------------+
```

**输出：**

```
+------------------+------------------+------------------+
| first_course     | second_course    | transition_count |
+------------------+------------------+------------------+
| Node.js          | Docker           | 2                |
| React Basics     | Node.js          | 2                |
| Docker           | AWS Fundamentals | 1                |
| JavaScript       | React Basics     | 1                |
| Python Basics    | React Basics     | 1                |
| Python Basics    | SQL Fundamentals | 1                |
| SQL Fundamentals | JavaScript       | 1                |
+------------------+------------------+------------------+
```

**解释：**

- **用户 1：**完成了 6 门课程，平均分为 4.5（满足顶尖学生）
- **用户 2：**完成了 5 门课程，平均分为 4.4（满足顶尖学生）
- **用户 3：**完成了 5 门课程但平均得分为 2.8（不满足资格）
- **用户 4：**只完成了 3 门课程（不满足资格）
- **顶尖学生的课程对：**

  - 用户 1：Python Basics → SQL Fundamentals → JavaScript → React Basics → Node.js → Docker
  - 用户 2：Python Basics → React Basics → Node.js → Docker → AWS Fundamentals
  - 最常见的路径：Node.js → Docker (2 次)，React Basics → Node.js (2 次)

结果按 transition\_count 降序排列，然后按 first\_course 升序排列，再按 second\_course 升序排列。

## English Statement

Table: `course_completions`

```
+-------------------+---------+
| Column Name       | Type    | 
+-------------------+---------+
| user_id           | int     |
| course_id         | int     |
| course_name       | varchar |
| completion_date   | date    |
| course_rating     | int     |
+-------------------+---------+
(user_id, course_id) is the combination of columns with unique values for this table.
Each row represents a completed course by a user with their rating (1-5 scale).
```

Write a solution to identify **skill mastery pathways** by analyzing course completion sequences among top-performing students:

- Consider only **top-performing students** (those who completed **at least** `5` **courses** with an **average rating of** `4` **or higher**).
- For each top performer, identify the **sequence of courses** they completed in chronological order.
- Find all **consecutive course pairs** (`Course A → Course B`) taken by these students.
- Return the **pair frequency**, identifying which course transitions are most common among high achievers.

Return *the result table ordered by* *pair frequency in **descending** order* *and then by first course name and second course name in **ascending** order*.

The result format is in the following example.

**Example:**

**Input:**

course\_completions table:

```
+---------+-----------+------------------+-----------------+---------------+
| user_id | course_id | course_name      | completion_date | course_rating |
+---------+-----------+------------------+-----------------+---------------+
| 1       | 101       | Python Basics    | 2024-01-05      | 5             |
| 1       | 102       | SQL Fundamentals | 2024-02-10      | 4             |
| 1       | 103       | JavaScript       | 2024-03-15      | 5             |
| 1       | 104       | React Basics     | 2024-04-20      | 4             |
| 1       | 105       | Node.js          | 2024-05-25      | 5             |
| 1       | 106       | Docker           | 2024-06-30      | 4             |
| 2       | 101       | Python Basics    | 2024-01-08      | 4             |
| 2       | 104       | React Basics     | 2024-02-14      | 5             |
| 2       | 105       | Node.js          | 2024-03-20      | 4             |
| 2       | 106       | Docker           | 2024-04-25      | 5             |
| 2       | 107       | AWS Fundamentals | 2024-05-30      | 4             |
| 3       | 101       | Python Basics    | 2024-01-10      | 3             |
| 3       | 102       | SQL Fundamentals | 2024-02-12      | 3             |
| 3       | 103       | JavaScript       | 2024-03-18      | 3             |
| 3       | 104       | React Basics     | 2024-04-22      | 2             |
| 3       | 105       | Node.js          | 2024-05-28      | 3             |
| 4       | 101       | Python Basics    | 2024-01-12      | 5             |
| 4       | 108       | Data Science     | 2024-02-16      | 5             |
| 4       | 109       | Machine Learning | 2024-03-22      | 5             |
+---------+-----------+------------------+-----------------+---------------+
```

**Output:**

```
+------------------+------------------+------------------+
| first_course     | second_course    | transition_count |
+------------------+------------------+------------------+
| Node.js          | Docker           | 2                |
| React Basics     | Node.js          | 2                |
| Docker           | AWS Fundamentals | 1                |
| JavaScript       | React Basics     | 1                |
| Python Basics    | React Basics     | 1                |
| Python Basics    | SQL Fundamentals | 1                |
| SQL Fundamentals | JavaScript       | 1                |
+------------------+------------------+------------------+
```

**Explanation:**

- **User 1**: Completed 6 courses with average rating 4.5 (qualifies as top performer)
- **User 2**: Completed 5 courses with average rating 4.4 (qualifies as top performer)
- **User 3**: Completed 5 courses but average rating is 2.8 (does not qualify)
- **User 4**: Completed only 3 courses (does not qualify)
- **Course Pairs Among Top Performers**:

  - User 1: Python Basics → SQL Fundamentals → JavaScript → React Basics → Node.js → Docker
  - User 2: Python Basics → React Basics → Node.js → Docker → AWS Fundamentals
  - Most common transitions: Node.js → Docker (2 times), React Basics → Node.js (2 times)

Results are ordered by transition\_count in descending order, then by first\_course in ascending order, and then by second\_course in ascending order.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
