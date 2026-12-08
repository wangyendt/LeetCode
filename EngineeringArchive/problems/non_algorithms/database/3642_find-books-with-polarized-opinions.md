---
id: "3642"
slug: "find-books-with-polarized-opinions"
difficulty: "Medium"
category: "Database"
tags: []
ac_rate: 40.569116303354654
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-books-with-polarized-opinions/"
leetcode_com_url: "https://leetcode.com/problems/find-books-with-polarized-opinions/"
---

# 3642. 查找有两极分化观点的书籍 / Find Books with Polarized Opinions

## 中文题目

表：`books`

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| book_id     | int     |
| title       | varchar |
| author      | varchar |
| genre       | varchar |
| pages       | int     |
+-------------+---------+
book_id 是这张表的唯一主键。
每一行包含关于一本书的信息，包括其类型和页数。
```

表：`reading_sessions`

```
+----------------+---------+
| Column Name    | Type    |
+----------------+---------+
| session_id     | int     |
| book_id        | int     |
| reader_name    | varchar |
| pages_read     | int     |
| session_rating | int     |
+----------------+---------+
session_id 是这张表的唯一主键。
每一行代表一次阅读事件，有人阅读了书籍的一部分。session_rating 在 1-5 的范围内。
```

编写一个解决方案来找到具有 **两极分化观点** 的书 - 同时获得不同读者极高和极低评分的书籍。

- 如果一本书有至少一个大于等于 `4` 的评分和至少一个小于等于 `2` 的评分则是有两极分化观点的书
- 只考虑有至少 `5` 次阅读事件的书籍
- 按 `highest_rating - lowest_rating` 计算评分差幅 **rating spread**
- 按极端评分（评分小于等于 `2` 或大于等于 `4`）的数量除以总阅读事件计算 **极化得分 polarization score**
- **只包含** 极化得分大于等于 `0.6` 的书（至少 `60%` 极端评分）

返回结果表按极化得分 **降序** 排序，然后按标题 **降序** 排序。

极化得分应舍入到 2 位小数。

返回格式如下所示。

**示例：**

**输入：**

books 表：

```
+---------+------------------------+---------------+----------+-------+
| book_id | title                  | author        | genre    | pages |
+---------+------------------------+---------------+----------+-------+
| 1       | The Great Gatsby       | F. Scott      | Fiction  | 180   |
| 2       | To Kill a Mockingbird  | Harper Lee    | Fiction  | 281   |
| 3       | 1984                   | George Orwell | Dystopian| 328   |
| 4       | Pride and Prejudice    | Jane Austen   | Romance  | 432   |
| 5       | The Catcher in the Rye | J.D. Salinger | Fiction  | 277   |
+---------+------------------------+---------------+----------+-------+
```

reading\_sessions 表：

```
+------------+---------+-------------+------------+----------------+
| session_id | book_id | reader_name | pages_read | session_rating |
+------------+---------+-------------+------------+----------------+
| 1          | 1       | Alice       | 50         | 5              |
| 2          | 1       | Bob         | 60         | 1              |
| 3          | 1       | Carol       | 40         | 4              |
| 4          | 1       | David       | 30         | 2              |
| 5          | 1       | Emma        | 45         | 5              |
| 6          | 2       | Frank       | 80         | 4              |
| 7          | 2       | Grace       | 70         | 4              |
| 8          | 2       | Henry       | 90         | 5              |
| 9          | 2       | Ivy         | 60         | 4              |
| 10         | 2       | Jack        | 75         | 4              |
| 11         | 3       | Kate        | 100        | 2              |
| 12         | 3       | Liam        | 120        | 1              |
| 13         | 3       | Mia         | 80         | 2              |
| 14         | 3       | Noah        | 90         | 1              |
| 15         | 3       | Olivia      | 110        | 4              |
| 16         | 3       | Paul        | 95         | 5              |
| 17         | 4       | Quinn       | 150        | 3              |
| 18         | 4       | Ruby        | 140        | 3              |
| 19         | 5       | Sam         | 80         | 1              |
| 20         | 5       | Tara        | 70         | 2              |
+------------+---------+-------------+------------+----------------+
```

**输出：**

```
+---------+------------------+---------------+-----------+-------+---------------+--------------------+
| book_id | title            | author        | genre     | pages | rating_spread | polarization_score |
+---------+------------------+---------------+-----------+-------+---------------+--------------------+
| 1       | The Great Gatsby | F. Scott      | Fiction   | 180   | 4             | 1.00               |
| 3       | 1984             | George Orwell | Dystopian | 328   | 4             | 1.00               |
+---------+------------------+---------------+-----------+-------+---------------+--------------------+
```

**解释：**

- **了不起的盖茨比（book\_id = 1）：**

  - 有 5 次阅读事件（满足最少要求）
  - 评分：5, 1, 4, 2, 5
  - 大于等于 4 的评分：5，4，5（3 次事件）
  - 小于等于 2 的评分：1，2（2 次事件）
  - 评分差：5 - 1 = 4
  - 极端评分（≤2 或 ≥4）：所有 5 次事件（5，1，4，2，5）
  - 极化得分：5/5 = 1.00（≥ 0.6，符合）
- **1984 (book\_id = 3):**

  - 有 6 次阅读事件（满足最少要求）
  - 评分：2，1，2，1，4，5
  - 大于等于 4 的评分：4，5（2 次事件）
  - 小于等于 2 的评分：2，1，2，1（4 次事件）
  - 评分差：5 - 1 = 4
  - 极端评分（≤2 或 ≥4）：所有 6 次事件（2，1，2，1，4，5）
  - 极化得分：6/6 = 1.00 (≥ 0.6，符合）
- **未包含的书：**

  - 杀死一只知更鸟（book\_id = 2）：所有评分为 4-5，没有低分（≤2）
  - 傲慢与偏见（book\_id = 4）：只有 2 次事件（< 最少 5 次）
  - 麦田里的守望者（book\_id = 5）：只有 2 次事件（< 最少 5 次）

结果表按极化得分降序排序，然后按标题降序排序。

## English Statement

Table: `books`

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| book_id     | int     |
| title       | varchar |
| author      | varchar |
| genre       | varchar |
| pages       | int     |
+-------------+---------+
book_id is the unique ID for this table.
Each row contains information about a book including its genre and page count.
```

Table: `reading_sessions`

```
+----------------+---------+
| Column Name    | Type    |
+----------------+---------+
| session_id     | int     |
| book_id        | int     |
| reader_name    | varchar |
| pages_read     | int     |
| session_rating | int     |
+----------------+---------+
session_id is the unique ID for this table.
Each row represents a reading session where someone read a portion of a book. session_rating is on a scale of 1-5.
```

Write a solution to find books that have **polarized opinions** - books that receive both very high ratings and very low ratings from different readers.

- A book has polarized opinions if it has `at least one rating ≥ 4` and `at least one rating ≤ 2`
- Only consider books that have **at least** `5` **reading sessions**
- Calculate the **rating spread** as (`highest_rating - lowest_rating`)
- Calculate the **polarization score** as the number of extreme ratings (`ratings ≤ 2 or ≥ 4`) divided by total sessions
- **Only include** books where `polarization score ≥ 0.6` (at least `60%` extreme ratings)

Return *the result table ordered by polarization score in **descending** order, then by title in **descending** order*.  
 The *polarization score* should be rounded to 2 decimal places.

The result format is in the following example.

**Example:**

**Input:**

books table:

```
+---------+------------------------+---------------+----------+-------+
| book_id | title                  | author        | genre    | pages |
+---------+------------------------+---------------+----------+-------+
| 1       | The Great Gatsby       | F. Scott      | Fiction  | 180   |
| 2       | To Kill a Mockingbird  | Harper Lee    | Fiction  | 281   |
| 3       | 1984                   | George Orwell | Dystopian| 328   |
| 4       | Pride and Prejudice    | Jane Austen   | Romance  | 432   |
| 5       | The Catcher in the Rye | J.D. Salinger | Fiction  | 277   |
+---------+------------------------+---------------+----------+-------+
```

reading\_sessions table:

```
+------------+---------+-------------+------------+----------------+
| session_id | book_id | reader_name | pages_read | session_rating |
+------------+---------+-------------+------------+----------------+
| 1          | 1       | Alice       | 50         | 5              |
| 2          | 1       | Bob         | 60         | 1              |
| 3          | 1       | Carol       | 40         | 4              |
| 4          | 1       | David       | 30         | 2              |
| 5          | 1       | Emma        | 45         | 5              |
| 6          | 2       | Frank       | 80         | 4              |
| 7          | 2       | Grace       | 70         | 4              |
| 8          | 2       | Henry       | 90         | 5              |
| 9          | 2       | Ivy         | 60         | 4              |
| 10         | 2       | Jack        | 75         | 4              |
| 11         | 3       | Kate        | 100        | 2              |
| 12         | 3       | Liam        | 120        | 1              |
| 13         | 3       | Mia         | 80         | 2              |
| 14         | 3       | Noah        | 90         | 1              |
| 15         | 3       | Olivia      | 110        | 4              |
| 16         | 3       | Paul        | 95         | 5              |
| 17         | 4       | Quinn       | 150        | 3              |
| 18         | 4       | Ruby        | 140        | 3              |
| 19         | 5       | Sam         | 80         | 1              |
| 20         | 5       | Tara        | 70         | 2              |
+------------+---------+-------------+------------+----------------+
```

**Output:**

```
+---------+------------------+---------------+-----------+-------+---------------+--------------------+
| book_id | title            | author        | genre     | pages | rating_spread | polarization_score |
+---------+------------------+---------------+-----------+-------+---------------+--------------------+
| 1       | The Great Gatsby | F. Scott      | Fiction   | 180   | 4             | 1.00               |
| 3       | 1984             | George Orwell | Dystopian | 328   | 4             | 1.00               |
+---------+------------------+---------------+-----------+-------+---------------+--------------------+
```

**Explanation:**

- **The Great Gatsby (book\_id = 1):**

  - Has 5 reading sessions (meets minimum requirement)
  - Ratings: 5, 1, 4, 2, 5
  - Has ratings ≥ 4: 5, 4, 5 (3 sessions)
  - Has ratings ≤ 2: 1, 2 (2 sessions)
  - Rating spread: 5 - 1 = 4
  - Extreme ratings (≤2 or ≥4): All 5 sessions (5, 1, 4, 2, 5)
  - Polarization score: 5/5 = 1.00 (≥ 0.6, qualifies)
- **1984 (book\_id = 3):**

  - Has 6 reading sessions (meets minimum requirement)
  - Ratings: 2, 1, 2, 1, 4, 5
  - Has ratings ≥ 4: 4, 5 (2 sessions)
  - Has ratings ≤ 2: 2, 1, 2, 1 (4 sessions)
  - Rating spread: 5 - 1 = 4
  - Extreme ratings (≤2 or ≥4): All 6 sessions (2, 1, 2, 1, 4, 5)
  - Polarization score: 6/6 = 1.00 (≥ 0.6, qualifies)
- **Books not included:**

  - To Kill a Mockingbird (book\_id = 2): All ratings are 4-5, no low ratings (≤2)
  - Pride and Prejudice (book\_id = 4): Only 2 sessions (< 5 minimum)
  - The Catcher in the Rye (book\_id = 5): Only 2 sessions (< 5 minimum)

The result table is ordered by polarization score in descending order, then by book title in descending order.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
