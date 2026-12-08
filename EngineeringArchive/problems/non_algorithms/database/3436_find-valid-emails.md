---
id: "3436"
slug: "find-valid-emails"
difficulty: "Easy"
category: "Database"
tags: ["database"]
ac_rate: 47.64608639401998
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-valid-emails/"
leetcode_com_url: "https://leetcode.com/problems/find-valid-emails/"
---

# 3436. 查找合法邮箱 / Find Valid Emails

## 中文题目

表：`Users`

```
+-----------------+---------+
| Column Name     | Type    |
+-----------------+---------+
| user_id         | int     |
| email           | varchar |
+-----------------+---------+
(user_id) 是这张表的唯一主键。
每一行包含用户的唯一 ID 和邮箱地址。
```

编写一个解决方案来查找所有 **合法邮箱地址**。一个合法的邮箱地址符合下述条件：

- 只包含一个 `@` 符号。
- 以 `.com` 结尾。
- `@` 符号前面的部分只包含 **字母数字** 字符和 **下划线**。
- `@` 符号后面与 `.com` 前面的部分 包含 **只有字母** 的域名。

返回结果表以 `user_id` **升序** 排序。

**示例：**

**输入：**

Users 表：

```
+---------+---------------------+
| user_id | email               |
+---------+---------------------+
| 1       | alice@example.com   |
| 2       | bob_at_example.com  |
| 3       | charlie@example.net |
| 4       | david@domain.com    |
| 5       | eve@invalid         |
+---------+---------------------+
```

**输出：**

```
+---------+-------------------+
| user_id | email             |
+---------+-------------------+
| 1       | alice@example.com |
| 4       | david@domain.com  |
+---------+-------------------+
```

**解释：**

- **alice@example.com** 是合法的因为它包含一个 `@`，alice 是只有字母数字的，并且 example.com 以字母开始并以 .com 结束。
- **bob\_at\_example.com** 是不合法的因为它包含下划线但没有 `@`。
- **charlie@example.net** 是不合法的因为域名没有以 `.com` 结尾。
- **david@domain.com** 是合法的因为它满足所有条件。
- **eve@invalid** 是不合法的因为域名没有以 `.com` 结尾。

结果表以 user\_id 升序排序。

## English Statement

Table: `Users`

```
+-----------------+---------+
| Column Name     | Type    |
+-----------------+---------+
| user_id         | int     |
| email           | varchar |
+-----------------+---------+
(user_id) is the unique key for this table.
Each row contains a user's unique ID and email address.
```

Write a solution to find all the **valid email addresses**. A valid email address meets the following criteria:

- It contains exactly one `@` symbol.
- It ends with `.com`.
- The part before the `@` symbol contains only **alphanumeric** characters and **underscores**.
- The part after the `@` symbol and before `.com` contains a domain name **that contains only letters**.

Return *the result table ordered by* `user_id` *in* **ascending** *order*.

**Example:**

**Input:**

Users table:

```
+---------+---------------------+
| user_id | email               |
+---------+---------------------+
| 1       | alice@example.com   |
| 2       | bob_at_example.com  |
| 3       | charlie@example.net |
| 4       | david@domain.com    |
| 5       | eve@invalid         |
+---------+---------------------+
```

**Output:**

```
+---------+-------------------+
| user_id | email             |
+---------+-------------------+
| 1       | alice@example.com |
| 4       | david@domain.com  |
+---------+-------------------+
```

**Explanation:**

- **alice@example.com** is valid because it contains one `@`, alice is alphanumeric, and example.com starts with a letter and ends with .com.
- **bob\_at\_example.com** is invalid because it contains an underscore instead of an `@`.
- **charlie@example.net** is invalid because the domain does not end with `.com`.
- **david@domain.com** is valid because it meets all criteria.
- **eve@invalid** is invalid because the domain does not end with `.com`.

Result table is ordered by user\_id in ascending order.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
