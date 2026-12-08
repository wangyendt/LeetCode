---
id: "3705"
slug: "find-golden-hour-customers"
difficulty: "Medium"
category: "Database"
tags: []
ac_rate: 36.02589794974565
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-golden-hour-customers/"
leetcode_com_url: "https://leetcode.com/problems/find-golden-hour-customers/"
---

# 3705. 寻找黄金时段客户 / Find Golden Hour Customers

## 中文题目

表：`restaurant_orders`

```
+------------------+----------+
| Column Name      | Type     | 
+------------------+----------+
| order_id         | int      |
| customer_id      | int      |
| order_timestamp  | datetime |
| order_amount     | decimal  |
| payment_method   | varchar  |
| order_rating     | int      |
+------------------+----------+
order_id 是这张表的唯一主键。
payment_method 可以是 cash，card 或 app。
order_rating 在 1 到 5 之间，其中 5 是最佳（如果没有评分则是 NULL）。
order_timestamp 同时包含日期和时间信息。
```

编写一个解决方案来寻找 **黄金时间客户** - 高峰时段持续订购且满意度高的客户。客户若满足以下所有条件，则被视为 **黄金时段客户**：

- 进行 **至少** `3` 笔订单。
- 他们有 **至少** `60%` 的订单在 **高峰时间** 中（`11:00`-`14:00` 或 `18:00`-`21:00`）。
- 他们的 **平均评分** 至少为 `4.0`，四舍五入到小数点后 `2` 位。
- 已评价至少 `50%` 的订单。

返回结果表按 `average_rating` **降序** 排序，然后按 `customer_id` **降序** 排序。

结果格式如下所示。

**示例：**

**输入：**

restaurant\_orders 表：

```
+----------+-------------+---------------------+--------------+----------------+--------------+
| order_id | customer_id | order_timestamp     | order_amount | payment_method | order_rating |
+----------+-------------+---------------------+--------------+----------------+--------------+
| 1        | 101         | 2024-03-01 12:30:00 | 25.50        | card           | 5            |
| 2        | 101         | 2024-03-02 19:15:00 | 32.00        | app            | 4            |
| 3        | 101         | 2024-03-03 13:45:00 | 28.75        | card           | 5            |
| 4        | 101         | 2024-03-04 20:30:00 | 41.00        | app            | NULL         |
| 5        | 102         | 2024-03-01 11:30:00 | 18.50        | cash           | 4            |
| 6        | 102         | 2024-03-02 12:00:00 | 22.00        | card           | 3            |
| 7        | 102         | 2024-03-03 15:30:00 | 19.75        | cash           | NULL         |
| 8        | 103         | 2024-03-01 19:00:00 | 55.00        | app            | 5            |
| 9        | 103         | 2024-03-02 20:45:00 | 48.50        | app            | 4            |
| 10       | 103         | 2024-03-03 18:30:00 | 62.00        | card           | 5            |
| 11       | 104         | 2024-03-01 10:00:00 | 15.00        | cash           | 3            |
| 12       | 104         | 2024-03-02 09:30:00 | 18.00        | cash           | 2            |
| 13       | 104         | 2024-03-03 16:00:00 | 20.00        | card           | 3            |
| 14       | 105         | 2024-03-01 12:15:00 | 30.00        | app            | 4            |
| 15       | 105         | 2024-03-02 13:00:00 | 35.50        | app            | 5            |
| 16       | 105         | 2024-03-03 11:45:00 | 28.00        | card           | 4            |
+----------+-------------+---------------------+--------------+----------------+--------------+
```

**输出：**

```
+-------------+--------------+----------------------+----------------+
| customer_id | total_orders | peak_hour_percentage | average_rating |
+-------------+--------------+----------------------+----------------+
| 103         | 3            | 100                  | 4.67           |
| 101         | 4            | 100                  | 4.67           |
| 105         | 3            | 100                  | 4.33           |
+-------------+--------------+----------------------+----------------+
```

**解释：**

- **客户 101：**

  - 总订单数：4（至少 3 笔）
  - 高峰时间订单：4 笔中有 4 笔（12:30，19:15，13:45 和 20:30 在高峰时间）
  - 高峰时间占比：100%（至少 60%）
  - 已评分的订单：4 笔中有 3 笔（75% 评分完成率）
  - 平均评分：(5+4+5)/3 = 4.67（至少 4.0）
  - 结果：**黄金时段客户**
- **客户 102**:

  - 总订单数：3（至少 3 笔）
  - 高峰时间订单：3 笔中有 2 笔（11:30，12:00 都在高峰时间，但 15:30 不是）
  - 高峰时间占比：2/3 = 66.67%（至少 60%）
  - 已评分的订单：3 笔中有 2 笔（66.67% 评分完成率）
  - 平均评分：(4+3)/2 = 3.5（少于 4.0）
  - 结果：**不是黄金时段客户**（平均评分太低）
- **客户 103**:

  - 总订单数：3（至少 3 笔）
  - 高峰时间订单：3 笔中有 3 （19:00，20:45，18:30 都在傍晚高峰时间）
  - 高峰时间占比：3/3 = 100%（至少 60%）
  - 已评分的订单：3 笔中有 3 笔（100% 评分完成率）
  - 平均评分：(5+4+5)/3 = 4.67（至少 4.0）
  - 结果：**黄金时段客户**
- **客户 104**:

  - 总订单数：3（至少 3 笔）
  - 高峰时间订单：3 笔中有 0 笔（10:00，09:30，16:00 都不在高峰时间）
  - 高峰时间占比：0/3 = 0%（至少 60%）
  - 结果：**不是黄金时段客户**（高峰时段订单不足）
- **客户 105**:

  - 总订单数：3（至少 3 笔）
  - 高峰时间订单：3 笔中有 3 笔（12:15，13:00，11:45 都在中午高峰时间）
  - 高峰时间占比：3/3 = 100%（至少 60%）
  - 已评分的订单：3 笔中有 3 笔（100% 评分完成率）
  - 平均评分：(4+5+4)/3 = 4.33（至少 4.0）
  - 结果：**黄金时段客户**

结果表按 average\_rating 降序排序，然后按 customer\_id 降序排序。

## English Statement

Table: `restaurant_orders`

```
+------------------+----------+
| Column Name      | Type     | 
+------------------+----------+
| order_id         | int      |
| customer_id      | int      |
| order_timestamp  | datetime |
| order_amount     | decimal  |
| payment_method   | varchar  |
| order_rating     | int      |
+------------------+----------+
order_id is the unique identifier for this table.
payment_method can be cash, card, or app.
order_rating is between 1 and 5, where 5 is the best (NULL if not rated).
order_timestamp contains both date and time information.
```

Write a solution to find **golden hour customers** - customers who consistently order during peak hours and provide high satisfaction. A customer is a **golden hour customer** if they meet ALL the following criteria:

- Made **at least** `3` orders.
- **At least** `60%` of their orders are during **peak hours** (`11:00`-`14:00` or `18:00`-`21:00`).
- Their **average rating** for rated orders is at least `4.0,` round it to`  2  `decimal places.
- Have rated **at least** `50%` of their orders.

Return *the result table ordered by* `average_rating` *in **descending** order, then by* `customer_id`​​​​​​​ *in **descending** order*.

The result format is in the following example.

**Example:**

**Input:**

restaurant\_orders table:

```
+----------+-------------+---------------------+--------------+----------------+--------------+
| order_id | customer_id | order_timestamp     | order_amount | payment_method | order_rating |
+----------+-------------+---------------------+--------------+----------------+--------------+
| 1        | 101         | 2024-03-01 12:30:00 | 25.50        | card           | 5            |
| 2        | 101         | 2024-03-02 19:15:00 | 32.00        | app            | 4            |
| 3        | 101         | 2024-03-03 13:45:00 | 28.75        | card           | 5            |
| 4        | 101         | 2024-03-04 20:30:00 | 41.00        | app            | NULL         |
| 5        | 102         | 2024-03-01 11:30:00 | 18.50        | cash           | 4            |
| 6        | 102         | 2024-03-02 12:00:00 | 22.00        | card           | 3            |
| 7        | 102         | 2024-03-03 15:30:00 | 19.75        | cash           | NULL         |
| 8        | 103         | 2024-03-01 19:00:00 | 55.00        | app            | 5            |
| 9        | 103         | 2024-03-02 20:45:00 | 48.50        | app            | 4            |
| 10       | 103         | 2024-03-03 18:30:00 | 62.00        | card           | 5            |
| 11       | 104         | 2024-03-01 10:00:00 | 15.00        | cash           | 3            |
| 12       | 104         | 2024-03-02 09:30:00 | 18.00        | cash           | 2            |
| 13       | 104         | 2024-03-03 16:00:00 | 20.00        | card           | 3            |
| 14       | 105         | 2024-03-01 12:15:00 | 30.00        | app            | 4            |
| 15       | 105         | 2024-03-02 13:00:00 | 35.50        | app            | 5            |
| 16       | 105         | 2024-03-03 11:45:00 | 28.00        | card           | 4            |
+----------+-------------+---------------------+--------------+----------------+--------------+
```

**Output:**

```
+-------------+--------------+----------------------+----------------+
| customer_id | total_orders | peak_hour_percentage | average_rating |
+-------------+--------------+----------------------+----------------+
| 103         | 3            | 100                  | 4.67           |
| 101         | 4            | 100                  | 4.67           |
| 105         | 3            | 100                  | 4.33           |
+-------------+--------------+----------------------+----------------+
```

**Explanation:**

- **Customer 101**:

  - Total orders: 4 (at least 3)
  - Peak hour orders: 4 out of 4 (12:30, 19:15, 13:45, and 20:30 are in peak hours)
  - Peak hour percentage: 100% (at least 60%)
  - Rated orders: 3 out of 4 (75% rating completion)
  - Average rating: (5+4+5)/3 = 4.67 (at least 4.0)
  - Result: **Golden hour customer**
- **Customer 102**:

  - Total orders: 3 (at least 3)
  - Peak hour orders: 2 out of 3 (11:30, 12:00 are in peak hours; 15:30 is not)
  - Peak hour percentage: 2/3 = 66.67% (at least 60%)
  - Rated orders: 2 out of 3 (66.67% rating completion)
  - Average rating: (4+3)/2 = 3.5 (less than 4.0)
  - Result: **Not a golden hour customer** (average rating too low)
- **Customer 103**:

  - Total orders: 3 (at least 3)
  - Peak hour orders: 3 out of 3 (19:00, 20:45, 18:30 all in evening peak)
  - Peak hour percentage: 3/3 = 100% (at least 60%)
  - Rated orders: 3 out of 3 (100% rating completion)
  - Average rating: (5+4+5)/3 = 4.67 (at least 4.0)
  - Result: **Golden hour customer**
- **Customer 104**:

  - Total orders: 3 (at least 3)
  - Peak hour orders: 0 out of 3 (10:00, 09:30, 16:00 all outside peak hours)
  - Peak hour percentage: 0/3 = 0% (less than 60%)
  - Result: **Not a golden hour customer** (insufficient peak hour orders)
- **Customer 105**:

  - Total orders: 3 (at least 3)
  - Peak hour orders: 3 out of 3 (12:15, 13:00, 11:45 all in lunch peak)
  - Peak hour percentage: 3/3 = 100% (at least 60%)
  - Rated orders: 3 out of 3 (100% rating completion)
  - Average rating: (4+5+4)/3 = 4.33 (at least 4.0)
  - Result: **Golden hour customer**

The results table is ordered by average\_rating DESC, then customer\_id DESC.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
