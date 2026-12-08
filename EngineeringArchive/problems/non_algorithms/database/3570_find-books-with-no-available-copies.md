---
id: "3570"
slug: "find-books-with-no-available-copies"
difficulty: "Easy"
category: "Database"
tags: ["database"]
ac_rate: 47.979474021808855
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-books-with-no-available-copies/"
leetcode_com_url: "https://leetcode.com/problems/find-books-with-no-available-copies/"
---

# 3570. 查找无可用副本的书籍 / Find Books with No Available Copies

## 中文题目

表：`library_books`

```
+------------------+---------+
| Column Name      | Type    |
+------------------+---------+
| book_id          | int     |
| title            | varchar |
| author           | varchar |
| genre            | varchar |
| publication_year | int     |
| total_copies     | int     |
+------------------+---------+
book_id 是这张表的唯一主键。
每一行包含图书馆中一本书的信息，包括图书馆拥有的副本总数。
```

表：`borrowing_records`

```
+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| record_id     | int     |
| book_id       | int     |
| borrower_name | varchar |
| borrow_date   | date    |
| return_date   | date    |
+---------------+---------+
record_id 是这张表的唯一主键。
每一行代表一笔借阅交易并且如果这本书目前被借出并且还没有被归还，return_date 为 NULL。
```

编写一个解决方案以找到 **所有** **当前被借出（未归还）** 且图书馆中 **无可用副本** 的书籍。

- 如果存在一条借阅记录，其 `return_date` 为 **NULL**，那么这本书被认为 **当前是借出的**。

返回结果表按当前借阅者数量 **降序** 排列，然后按书名 **升序** 排列。

结果格式如下所示。

**示例：**

**输入：**

library\_books 表：

```
+---------+------------------------+------------------+----------+------------------+--------------+
| book_id | title                  | author           | genre    | publication_year | total_copies |
+---------+------------------------+------------------+----------+------------------+--------------+
| 1       | The Great Gatsby       | F. Scott         | Fiction  | 1925             | 3            |
| 2       | To Kill a Mockingbird  | Harper Lee       | Fiction  | 1960             | 3            |
| 3       | 1984                   | George Orwell    | Dystopian| 1949             | 1            |
| 4       | Pride and Prejudice    | Jane Austen      | Romance  | 1813             | 2            |
| 5       | The Catcher in the Rye | J.D. Salinger    | Fiction  | 1951             | 1            |
| 6       | Brave New World        | Aldous Huxley    | Dystopian| 1932             | 4            |
+---------+------------------------+------------------+----------+------------------+--------------+
```

borrowing\_records 表：

```
+-----------+---------+---------------+-------------+-------------+
| record_id | book_id | borrower_name | borrow_date | return_date |
+-----------+---------+---------------+-------------+-------------+
| 1         | 1       | Alice Smith   | 2024-01-15  | NULL        |
| 2         | 1       | Bob Johnson   | 2024-01-20  | NULL        |
| 3         | 2       | Carol White   | 2024-01-10  | 2024-01-25  |
| 4         | 3       | David Brown   | 2024-02-01  | NULL        |
| 5         | 4       | Emma Wilson   | 2024-01-05  | NULL        |
| 6         | 5       | Frank Davis   | 2024-01-18  | 2024-02-10  |
| 7         | 1       | Grace Miller  | 2024-02-05  | NULL        |
| 8         | 6       | Henry Taylor  | 2024-01-12  | NULL        |
| 9         | 2       | Ivan Clark    | 2024-02-12  | NULL        |
| 10        | 2       | Jane Adams    | 2024-02-15  | NULL        |
+-----------+---------+---------------+-------------+-------------+
```

**输出：**

```
+---------+------------------+---------------+-----------+------------------+-------------------+
| book_id | title            | author        | genre     | publication_year | current_borrowers |
+---------+------------------+---------------+-----------+------------------+-------------------+
| 1       | The Great Gatsby | F. Scott      | Fiction   | 1925             | 3                 | 
| 3       | 1984             | George Orwell | Dystopian | 1949             | 1                 |
+---------+------------------+---------------+-----------+------------------+-------------------+
```

**解释：**

- **The Great Gatsby (book\_id = 1)：**

  - 总副本数：3
  - 当前被 Alice Smith，Bob Johnson 和 Grace Miller 借阅（3 名借阅者）
  - 可用副本数：3 - 3 = 0
  - 因为 available\_copies = 0，所以被包含
- **1984 (book\_id = 3):**

  - 总副本数：1
  - 当前被 David Brown 借阅（1 名借阅者）
  - 可用副本数：1 - 1 = 0
  - 因为 available\_copies = 0，所以被包含
- **未被包含的书：**

  - To Kill a Mockingbird (book\_id = 2)：总副本数 = 3，当前借阅者 = 2，可用副本 = 1
  - Pride and Prejudice (book\_id = 4)：总副本数 = 2，当前借阅者 = 1，可用副本 = 1
  - The Catcher in the Rye (book\_id = 5)：总副本数 = 1，当前借阅者 = 0，可用副本 = 1
  - Brave New World (book\_id = 6)：总副本数 = 4，当前借阅者 = 1，可用副本 = 3
- **结果顺序：**

  - The Great Gatsby 有 3 名当前借阅者，排序第一
  - 1984 有 1 名当前借阅者，排序第二

输出表以 current\_borrowers 降序排序，然后以 book\_title 升序排序。

## English Statement

Table: `library_books`

```
+------------------+---------+
| Column Name      | Type    |
+------------------+---------+
| book_id          | int     |
| title            | varchar |
| author           | varchar |
| genre            | varchar |
| publication_year | int     |
| total_copies     | int     |
+------------------+---------+
book_id is the unique identifier for this table.
Each row contains information about a book in the library, including the total number of copies owned by the library.
```

Table: `borrowing_records`

```
+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| record_id     | int     |
| book_id       | int     |
| borrower_name | varchar |
| borrow_date   | date    |
| return_date   | date    |
+---------------+---------+
record_id is the unique identifier for this table.
Each row represents a borrowing transaction and return_date is NULL if the book is currently borrowed and hasn't been returned yet.
```

Write a solution to find **all books** that are **currently borrowed (not returned)** and have **zero copies available** in the library.

- A book is considered **currently borrowed** if there exists a borrowing record with a **NULL** `return_date`

Return *the result table ordered by current borrowers in **descending** order, then by book title in **ascending** order.*

The result format is in the following example.

**Example:**

**Input:**

library\_books table:

```
+---------+------------------------+------------------+----------+------------------+--------------+
| book_id | title                  | author           | genre    | publication_year | total_copies |
+---------+------------------------+------------------+----------+------------------+--------------+
| 1       | The Great Gatsby       | F. Scott         | Fiction  | 1925             | 3            |
| 2       | To Kill a Mockingbird  | Harper Lee       | Fiction  | 1960             | 3            |
| 3       | 1984                   | George Orwell    | Dystopian| 1949             | 1            |
| 4       | Pride and Prejudice    | Jane Austen      | Romance  | 1813             | 2            |
| 5       | The Catcher in the Rye | J.D. Salinger    | Fiction  | 1951             | 1            |
| 6       | Brave New World        | Aldous Huxley    | Dystopian| 1932             | 4            |
+---------+------------------------+------------------+----------+------------------+--------------+
```

borrowing\_records table:

```
+-----------+---------+---------------+-------------+-------------+
| record_id | book_id | borrower_name | borrow_date | return_date |
+-----------+---------+---------------+-------------+-------------+
| 1         | 1       | Alice Smith   | 2024-01-15  | NULL        |
| 2         | 1       | Bob Johnson   | 2024-01-20  | NULL        |
| 3         | 2       | Carol White   | 2024-01-10  | 2024-01-25  |
| 4         | 3       | David Brown   | 2024-02-01  | NULL        |
| 5         | 4       | Emma Wilson   | 2024-01-05  | NULL        |
| 6         | 5       | Frank Davis   | 2024-01-18  | 2024-02-10  |
| 7         | 1       | Grace Miller  | 2024-02-05  | NULL        |
| 8         | 6       | Henry Taylor  | 2024-01-12  | NULL        |
| 9         | 2       | Ivan Clark    | 2024-02-12  | NULL        |
| 10        | 2       | Jane Adams    | 2024-02-15  | NULL        |
+-----------+---------+---------------+-------------+-------------+
```

**Output:**

```
+---------+------------------+---------------+-----------+------------------+-------------------+
| book_id | title            | author        | genre     | publication_year | current_borrowers |
+---------+------------------+---------------+-----------+------------------+-------------------+
| 1       | The Great Gatsby | F. Scott      | Fiction   | 1925             | 3                 | 
| 3       | 1984             | George Orwell | Dystopian | 1949             | 1                 |
+---------+------------------+---------------+-----------+------------------+-------------------+
```

**Explanation:**

- **The Great Gatsby (book\_id = 1):**

  - Total copies: 3
  - Currently borrowed by Alice Smith, Bob Johnson, and Grace Miller (3 borrowers)
  - Available copies: 3 - 3 = 0
  - Included because available\_copies = 0
- **1984 (book\_id = 3):**

  - Total copies: 1
  - Currently borrowed by David Brown (1 borrower)
  - Available copies: 1 - 1 = 0
  - Included because available\_copies = 0
- **Books not included:**

  - To Kill a Mockingbird (book\_id = 2): Total copies = 3, current borrowers = 2, available = 1
  - Pride and Prejudice (book\_id = 4): Total copies = 2, current borrowers = 1, available = 1
  - The Catcher in the Rye (book\_id = 5): Total copies = 1, current borrowers = 0, available = 1
  - Brave New World (book\_id = 6): Total copies = 4, current borrowers = 1, available = 3
- **Result ordering:**

  - The Great Gatsby appears first with 3 current borrowers
  - 1984 appears second with 1 current borrower

Output table is ordered by current\_borrowers in descending order, then by book\_title in ascending order.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
