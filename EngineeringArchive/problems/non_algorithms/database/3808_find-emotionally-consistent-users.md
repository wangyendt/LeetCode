---
id: "3808"
slug: "find-emotionally-consistent-users"
difficulty: "Medium"
category: "Database"
tags: []
ac_rate: 50.58439793422126
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-emotionally-consistent-users/"
leetcode_com_url: "https://leetcode.com/problems/find-emotionally-consistent-users/"
---

# 3808. 寻找情绪一致的用户 / Find Emotionally Consistent Users

## 中文题目

表：`reactions`

```
+--------------+---------+
| Column Name  | Type    |
+--------------+---------+
| user_id      | int     |
| content_id   | int     |
| reaction     | varchar |
+--------------+---------+
(user_id, content_id) 是这张表的主键（值互不相同）。
每一行代表用户对某条内容的反应。
```

根据以下要求编写一个解决方案，以识别 **情绪一致的用户**：

- 为每个用户统计他们发送的总反应次数。
- 仅包含 **至少对** `5` **个不同内容项** 作出反应的用户。
- 如果用户 **至少** `60%` 的反应属于 **同一种类型**，则认为其 **情绪一致**。

返回结果表按 `reaction_ratio` **降序** 排序，然后按 `user_id` **升序** 排序。

**注意：**

- `reaction_ratio` 应该舍入到 `2` 位小数

结果格式如下所示。

**示例：**

**输入：**

reactions 表：

```
+---------+------------+----------+
| user_id | content_id | reaction |
+---------+------------+----------+
| 1       | 101        | like     |
| 1       | 102        | like     |
| 1       | 103        | like     |
| 1       | 104        | wow      |
| 1       | 105        | like     |
| 2       | 201        | like     |
| 2       | 202        | wow      |
| 2       | 203        | sad      |
| 2       | 204        | like     |
| 2       | 205        | wow      |
| 3       | 301        | love     |
| 3       | 302        | love     |
| 3       | 303        | love     |
| 3       | 304        | love     |
| 3       | 305        | love     |
+---------+------------+----------+
```

**输出：**

```
+---------+-------------------+----------------+
| user_id | dominant_reaction | reaction_ratio |
+---------+-------------------+----------------+
| 3       | love              | 1.00           |
| 1       | like              | 0.80           |
+---------+-------------------+----------------+
```

**解释：**

- **用户 1：**

  - 总反应数 = 5
  - 'like' 出现了 4 次
  - reaction\_ratio = 4 / 5 = 0.80
  - 满足 60% 一致的要求
- **用户 2：**

  - 总反应数 = 5
  - 出现最多的反应只出现了 2 次
  - reaction\_ratio = 2 / 5 = 0.40
  - 不满足一致的要求
- **用户 3：**

  - 总反应数 = 5
  - 'love' 出现了 5 次
  - reaction\_ratio = 5 / 5 = 1.00
  - 满足一致的要求

结果表按 reaction\_ratio 降序排序，然后按 user\_id 升序排序。

## English Statement

Table: `reactions`

```
+--------------+---------+
| Column Name  | Type    |
+--------------+---------+
| user_id      | int     |
| content_id   | int     |
| reaction     | varchar |
+--------------+---------+
(user_id, content_id) is the primary key (unique value) for this table.
Each row represents a reaction given by a user to a piece of content.
```

Write a solution to identify **emotionally consistent users** based on the following requirements:

- For each user, count the total number of reactions they have given.
- Only include users who have reacted to **at least** `5` **different content items**.
- A user is considered **emotionally consistent** if **at least** `60%` of their reactions are of the **same type**.

Return *the result table ordered by* `reaction_ratio` *in **descending** order and then by* `user_id` *in **ascending** order*.

**Note:**

- `reaction_ratio` should be rounded to `2` decimal places

The result format is in the following example.

**Example:**

**Input:**

reactions table:

```
+---------+------------+----------+
| user_id | content_id | reaction |
+---------+------------+----------+
| 1       | 101        | like     |
| 1       | 102        | like     |
| 1       | 103        | like     |
| 1       | 104        | wow      |
| 1       | 105        | like     |
| 2       | 201        | like     |
| 2       | 202        | wow      |
| 2       | 203        | sad      |
| 2       | 204        | like     |
| 2       | 205        | wow      |
| 3       | 301        | love     |
| 3       | 302        | love     |
| 3       | 303        | love     |
| 3       | 304        | love     |
| 3       | 305        | love     |
+---------+------------+----------+
```

**Output:**

```
+---------+-------------------+----------------+
| user_id | dominant_reaction | reaction_ratio |
+---------+-------------------+----------------+
| 3       | love              | 1.00           |
| 1       | like              | 0.80           |
+---------+-------------------+----------------+
```

**Explanation:**

- **User 1**:

  - Total reactions = 5
  - like appears 4 times
  - reaction\_ratio = 4 / 5 = 0.80
  - Meets the 60% consistency requirement
- **User 2**:

  - Total reactions = 5
  - Most frequent reaction appears only 2 times
  - reaction\_ratio = 2 / 5 = 0.40
  - Does not meet the consistency requirement
- **User 3**:

  - Total reactions = 5
  - 'love' appears 5 times
  - reaction\_ratio = 5 / 5 = 1.00
  - Meets the consistency requirement

The Results table is ordered by reaction\_ratio in descending order, then by user\_id in ascending order.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
