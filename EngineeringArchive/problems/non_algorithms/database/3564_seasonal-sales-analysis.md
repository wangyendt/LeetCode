---
id: "3564"
slug: "seasonal-sales-analysis"
difficulty: "Medium"
category: "Database"
tags: ["database"]
ac_rate: 54.58842063804647
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/seasonal-sales-analysis/"
leetcode_com_url: "https://leetcode.com/problems/seasonal-sales-analysis/"
---

# 3564. 季节性销售分析 / Seasonal Sales Analysis

## 中文题目

表：`sales`

```
+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| sale_id       | int     |
| product_id    | int     |
| sale_date     | date    |
| quantity      | int     |
| price         | decimal |
+---------------+---------+
sale_id 是这张表的唯一主键。
每一行包含一件产品的销售信息，包括 product_id，销售日期，销售数量，以及单价。
```

表：`products`

```
+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| product_id    | int     |
| product_name  | varchar |
| category      | varchar |
+---------------+---------+
product_id 是这张表的唯一主键。
每一行包含一件产品的信息，包括它的名字和分类。
```

编写一个解决方案来找到每个季节最受欢迎的产品分类。季节定义如下：

- **冬季**：十二月，一月，二月
- **春季**：三月，四月，五月
- **夏季**：六月，七月，八月
- **秋季**：九月，十月，十一月

一个 **分类** 的 **受欢迎度** 由某个 **季节** 的 **总销售量** 决定。如果有并列，选择总收入最高的类别 (`quantity × price`)。如果依然并列，返回字典序更小的分类。

返回结果表以季节 **升序** 排序。

结果格式如下所示。

**示例：**

**输入：**

sales 表：

```
+---------+------------+------------+----------+-------+
| sale_id | product_id | sale_date  | quantity | price |
+---------+------------+------------+----------+-------+
| 1       | 1          | 2023-01-15 | 5        | 10.00 |
| 2       | 2          | 2023-01-20 | 4        | 15.00 |
| 3       | 3          | 2023-03-10 | 3        | 18.00 |
| 4       | 4          | 2023-04-05 | 1        | 20.00 |
| 5       | 1          | 2023-05-20 | 2        | 10.00 |
| 6       | 2          | 2023-06-12 | 4        | 15.00 |
| 7       | 5          | 2023-06-15 | 5        | 12.00 |
| 8       | 3          | 2023-07-24 | 2        | 18.00 |
| 9       | 4          | 2023-08-01 | 5        | 20.00 |
| 10      | 5          | 2023-09-03 | 3        | 12.00 |
| 11      | 1          | 2023-09-25 | 6        | 10.00 |
| 12      | 2          | 2023-11-10 | 4        | 15.00 |
| 13      | 3          | 2023-12-05 | 6        | 18.00 |
| 14      | 4          | 2023-12-22 | 3        | 20.00 |
| 15      | 5          | 2024-02-14 | 2        | 12.00 |
+---------+------------+------------+----------+-------+
```

products 表：

```
+------------+-----------------+----------+
| product_id | product_name    | category |
+------------+-----------------+----------+
| 1          | Warm Jacket     | Apparel  |
| 2          | Designer Jeans  | Apparel  |
| 3          | Cutting Board   | Kitchen  |
| 4          | Smart Speaker   | Tech     |
| 5          | Yoga Mat        | Fitness  |
+------------+-----------------+----------+
```

**输出：**

```
+---------+----------+----------------+---------------+
| season  | category | total_quantity | total_revenue |
+---------+----------+----------------+---------------+
| Fall    | Apparel  | 10             | 120.00        |
| Spring  | Kitchen  | 3              | 54.00         |
| Summer  | Tech     | 5              | 100.00        |
| Winter  | Apparel  | 9              | 110.00        |
+---------+----------+----------------+---------------+
```

**解释：**

- **秋季（九月，十月，十一月）：**

  - 服装：售出 10 件商品（在 9 月有 6 件夹克，在 11 月 有 4 条牛仔裤），收入 $120.00（6×$10.00 + 4×$15.00）
  - 健身: 9 月售出 3 张瑜伽垫，收入 $36.00
  - 最受欢迎：服装总数量最多（10）
- **春季（三月，四月，五月）：**

  - 厨房：5 月 售出 3 张菜板，收入 $54.00
  - 科技：4 月 售出 1 台智能音箱，收入 $20.00
  - 服装: 五月售出 2 件保暖夹克，收入 $20.00
  - 最受欢迎：厨房总数量最多（3）且收入最多（$54.00）
- **夏季（六月，七月，八月****）：**

  - 服装：六月售出 4 件名牌牛仔裤，收入 $60.00
  - 健身：六月售出 5 张瑜伽垫，收入 $60.00
  - 厨房：七月售出 2 张菜板，收入 $36.00
  - 科技：八月售出 5 台智能音箱，收入 $100.00
  - 最受欢迎：科技和健身都有 5 件商品，但科技收入更多（$100.00 vs $60.00）
- **冬季（十二月，一月，二月****）：**

  - 服装：售出 9 件商品（一月有 5 件夹克和 4 条牛仔裤），收入 $110.00
  - 厨房：十二月售出 6 张菜板，收入 $108.00
  - 科技：十二月售出 3 台智能音箱，收入 $60.00
  - 健身：二月售出 2 张瑜伽垫，收入 $24.00
  - 最受欢迎：服装总数量最多（9）且收入最多（$110.00）

结果表以季节升序排序。

## English Statement

Table: `sales`

```
+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| sale_id       | int     |
| product_id    | int     |
| sale_date     | date    |
| quantity      | int     |
| price         | decimal |
+---------------+---------+
sale_id is the unique identifier for this table.
Each row contains information about a product sale including the product_id, date of sale, quantity sold, and price per unit.
```

Table: `products`

```
+---------------+---------+
| Column Name   | Type    |
+---------------+---------+
| product_id    | int     |
| product_name  | varchar |
| category      | varchar |
+---------------+---------+
product_id is the unique identifier for this table.
Each row contains information about a product including its name and category.
```

Write a solution to find the most popular product category for each season. The seasons are defined as:

- **Winter**: December, January, February
- **Spring**: March, April, May
- **Summer**: June, July, August
- **Fall**: September, October, November

The **popularity** of a **category** is determined by the **total quantity sold** in that **season**. If there is a **tie**, select the category with the highest **total revenue** (`quantity × price`). If there is still a tie, return the lexicographically smaller category.

Return *the result table ordered by season in **ascending** order*.

The result format is in the following example.

**Example:**

**Input:**

sales table:

```
+---------+------------+------------+----------+-------+
| sale_id | product_id | sale_date  | quantity | price |
+---------+------------+------------+----------+-------+
| 1       | 1          | 2023-01-15 | 5        | 10.00 |
| 2       | 2          | 2023-01-20 | 4        | 15.00 |
| 3       | 3          | 2023-03-10 | 3        | 18.00 |
| 4       | 4          | 2023-04-05 | 1        | 20.00 |
| 5       | 1          | 2023-05-20 | 2        | 10.00 |
| 6       | 2          | 2023-06-12 | 4        | 15.00 |
| 7       | 5          | 2023-06-15 | 5        | 12.00 |
| 8       | 3          | 2023-07-24 | 2        | 18.00 |
| 9       | 4          | 2023-08-01 | 5        | 20.00 |
| 10      | 5          | 2023-09-03 | 3        | 12.00 |
| 11      | 1          | 2023-09-25 | 6        | 10.00 |
| 12      | 2          | 2023-11-10 | 4        | 15.00 |
| 13      | 3          | 2023-12-05 | 6        | 18.00 |
| 14      | 4          | 2023-12-22 | 3        | 20.00 |
| 15      | 5          | 2024-02-14 | 2        | 12.00 |
+---------+------------+------------+----------+-------+
```

products table:

```
+------------+-----------------+----------+
| product_id | product_name    | category |
+------------+-----------------+----------+
| 1          | Warm Jacket     | Apparel  |
| 2          | Designer Jeans  | Apparel  |
| 3          | Cutting Board   | Kitchen  |
| 4          | Smart Speaker   | Tech     |
| 5          | Yoga Mat        | Fitness  |
+------------+-----------------+----------+
```

**Output:**

```
+---------+----------+----------------+---------------+
| season  | category | total_quantity | total_revenue |
+---------+----------+----------------+---------------+
| Fall    | Apparel  | 10             | 120.00        |
| Spring  | Kitchen  | 3              | 54.00         |
| Summer  | Tech     | 5              | 100.00        |
| Winter  | Apparel  | 9              | 110.00        |
+---------+----------+----------------+---------------+
```

**Explanation:**

- **Fall (Sep, Oct, Nov):**

  - Apparel: 10 items sold (6 Jackets in Sep, 4 Jeans in Nov), revenue $120.00 (6×$10.00 + 4×$15.00)
  - Fitness: 3 Yoga Mats sold in Sep, revenue $36.00
  - Most popular: Apparel with highest total quantity (10)
- **Spring (Mar, Apr, May):**

  - Kitchen: 3 Cutting Boards sold in Mar, revenue $54.00
  - Tech: 1 Smart Speaker sold in Apr, revenue $20.00
  - Apparel: 2 Warm Jackets sold in May, revenue $20.00
  - Most popular: Kitchen with highest total quantity (3) and highest revenue ($54.00)
- **Summer (Jun, Jul, Aug):**

  - Apparel: 4 Designer Jeans sold in Jun, revenue $60.00
  - Fitness: 5 Yoga Mats sold in Jun, revenue $60.00
  - Kitchen: 2 Cutting Boards sold in Jul, revenue $36.00
  - Tech: 5 Smart Speakers sold in Aug, revenue $100.00
  - Most popular: Tech and Fitness both have 5 items, but Tech has higher revenue ($100.00 vs $60.00)
- **Winter (Dec, Jan, Feb):**

  - Apparel: 9 items sold (5 Jackets in Jan, 4 Jeans in Jan), revenue $110.00
  - Kitchen: 6 Cutting Boards sold in Dec, revenue $108.00
  - Tech: 3 Smart Speakers sold in Dec, revenue $60.00
  - Fitness: 2 Yoga Mats sold in Feb, revenue $24.00
  - Most popular: Apparel with highest total quantity (9) and highest revenue ($110.00)

The result table is ordered by season in ascending order.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
