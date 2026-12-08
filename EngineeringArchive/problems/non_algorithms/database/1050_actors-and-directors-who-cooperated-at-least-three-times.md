---
id: "1050"
slug: "actors-and-directors-who-cooperated-at-least-three-times"
difficulty: "Easy"
category: "Database"
tags: ["database"]
ac_rate: 76.18668472396884
likes: 114
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/actors-and-directors-who-cooperated-at-least-three-times/"
leetcode_com_url: "https://leetcode.com/problems/actors-and-directors-who-cooperated-at-least-three-times/"
---

# 1050. 合作过至少三次的演员和导演 / Actors and Directors Who Cooperated At Least Three Times

## 中文题目

`ActorDirector` 表：

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| actor_id    | int     |
| director_id | int     |
| timestamp   | int     |
+-------------+---------+
timestamp 是这张表的主键(具有唯一值的列).
```

编写解决方案找出合作过至少三次的演员和导演的 id 对 `(actor_id, director_id)`

**示例 1：**

```
输入：
ActorDirector 表：
+-------------+-------------+-------------+
| actor_id    | director_id | timestamp   |
+-------------+-------------+-------------+
| 1           | 1           | 0           |
| 1           | 1           | 1           |
| 1           | 1           | 2           |
| 1           | 2           | 3           |
| 1           | 2           | 4           |
| 2           | 1           | 5           |
| 2           | 1           | 6           |
+-------------+-------------+-------------+
输出：
+-------------+-------------+
| actor_id    | director_id |
+-------------+-------------+
| 1           | 1           |
+-------------+-------------+
解释：
唯一的 id 对是 (1, 1)，他们恰好合作了 3 次。
```

## English Statement

Table: `ActorDirector`

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| actor_id    | int     |
| director_id | int     |
| timestamp   | int     |
+-------------+---------+
timestamp is the primary key (column with unique values) for this table.
```

Write a solution to find all the pairs `(actor_id, director_id)` where the actor has cooperated with the director at least three times.

Return the result table in **any order**.

The result format is in the following example.

**Example 1:**

```
Input: 
ActorDirector table:
+-------------+-------------+-------------+
| actor_id    | director_id | timestamp   |
+-------------+-------------+-------------+
| 1           | 1           | 0           |
| 1           | 1           | 1           |
| 1           | 1           | 2           |
| 1           | 2           | 3           |
| 1           | 2           | 4           |
| 2           | 1           | 5           |
| 2           | 1           | 6           |
+-------------+-------------+-------------+
Output: 
+-------------+-------------+
| actor_id    | director_id |
+-------------+-------------+
| 1           | 1           |
+-------------+-------------+
Explanation: The only pair is (1, 1) where they cooperated exactly 3 times.
```

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
