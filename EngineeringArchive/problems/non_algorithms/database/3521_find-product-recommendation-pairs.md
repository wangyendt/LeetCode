---
id: "3521"
slug: "find-product-recommendation-pairs"
difficulty: "Medium"
category: "Database"
tags: ["database"]
ac_rate: 59.465950833568805
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-product-recommendation-pairs/"
leetcode_com_url: "https://leetcode.com/problems/find-product-recommendation-pairs/"
---

# 3521. 查找推荐产品对 / Find Product Recommendation Pairs

## 中文题目

表：`ProductPurchases`

```
+-------------+------+
| Column Name | Type | 
+-------------+------+
| user_id     | int  |
| product_id  | int  |
| quantity    | int  |
+-------------+------+
(user_id, product_id) 是这张表的唯一主键。
每一行代表用户以特定数量购买的产品。
```

表：`ProductInfo`

```
+-------------+---------+
| Column Name | Type    | 
+-------------+---------+
| product_id  | int     |
| category    | varchar |
| price       | decimal |
+-------------+---------+
product_id 是这张表的唯一主键。
每一行表示一个产品的类别和价格。
```

亚马逊希望根据 **共同购买模式** 实现 “**购买此商品的用户还购买了...**” 功能。编写一个解决方案以实现：

1. 识别 **被同一客户一起频繁购买的** **不同** 产品对（其中 `product1_id` < `product2_id`）
2. 对于 **每个产品对**，确定有多少客户购买了这两种产品

如果 **至少有** `3` **位不同的** 客户同时购买了这两种产品，则认为该 **产品对** 适合推荐。

返回结果表以 **customer\_count** **降序** 排序，并且为了避免排序持平，以 `product1_id` **升序** 排序，并以 `product2_id` **升序** 排序。

结果格式如下所示。

**示例：**

**输入：**

ProductPurchases 表：

```
+---------+------------+----------+
| user_id | product_id | quantity |
+---------+------------+----------+
| 1       | 101        | 2        |
| 1       | 102        | 1        |
| 1       | 103        | 3        |
| 2       | 101        | 1        |
| 2       | 102        | 5        |
| 2       | 104        | 1        |
| 3       | 101        | 2        |
| 3       | 103        | 1        |
| 3       | 105        | 4        |
| 4       | 101        | 1        |
| 4       | 102        | 1        |
| 4       | 103        | 2        |
| 4       | 104        | 3        |
| 5       | 102        | 2        |
| 5       | 104        | 1        |
+---------+------------+----------+
```

ProductInfo 表：

```
+------------+-------------+-------+
| product_id | category    | price |
+------------+-------------+-------+
| 101        | Electronics | 100   |
| 102        | Books       | 20    |
| 103        | Clothing    | 35    |
| 104        | Kitchen     | 50    |
| 105        | Sports      | 75    |
+------------+-------------+-------+
```

**输出：**

```
+-------------+-------------+-------------------+-------------------+----------------+
| product1_id | product2_id | product1_category | product2_category | customer_count |
+-------------+-------------+-------------------+-------------------+----------------+
| 101         | 102         | Electronics       | Books             | 3              |
| 101         | 103         | Electronics       | Clothing          | 3              |
| 102         | 104         | Books             | Kitchen           | 3              |
+-------------+-------------+-------------------+-------------------+----------------+
```

**解释：**

- **产品对 (101, 102)：**

  - 被用户 1，2 和 4 购买（3 个消费者）
  - 产品 101 属于电子商品类别
  - 产品 102 属于图书类别
- **产品对 (101, 103)：**

  - 被用户 1，3 和 4 购买（3 个消费者）
  - 产品 101 属于电子商品类别
  - 产品 103 属于服装类别
- **产品对 (102, 104)：**

  - 被用户 2，4 和 5 购买（3 个消费者）
  - 产品 102 属于图书类别
  - 产品 104 属于厨房用品类别

结果以 customer\_count 降序排序。对于有相同 customer\_count 的产品对，将它们以 product1\_id 升序排序，然后以 product2\_id 升序排序。

## English Statement

Table: `ProductPurchases`

```
+-------------+------+
| Column Name | Type | 
+-------------+------+
| user_id     | int  |
| product_id  | int  |
| quantity    | int  |
+-------------+------+
(user_id, product_id) is the unique key for this table.
Each row represents a purchase of a product by a user in a specific quantity.
```

Table: `ProductInfo`

```
+-------------+---------+
| Column Name | Type    | 
+-------------+---------+
| product_id  | int     |
| category    | varchar |
| price       | decimal |
+-------------+---------+
product_id is the primary key for this table.
Each row assigns a category and price to a product.
```

Amazon wants to implement the **Customers who bought this also bought...** feature based on **co-purchase patterns**. Write a solution to :

1. Identify **distinct** product pairs frequently **purchased together by the same customers** (where `product1_id` < `product2_id`)
2. For **each product pair**, determine how many customers purchased **both** products

**A product pair** is considered for recommendation **if** **at least** `3` **different** customers have purchased **both products**.

Return *the* *result table ordered by **customer\_count** in **descending** order, and in case of a tie, by* `product1_id` *in **ascending** order, and then by* `product2_id` *in **ascending** order*.

The result format is in the following example.

**Example:**

**Input:**

ProductPurchases table:

```
+---------+------------+----------+
| user_id | product_id | quantity |
+---------+------------+----------+
| 1       | 101        | 2        |
| 1       | 102        | 1        |
| 1       | 103        | 3        |
| 2       | 101        | 1        |
| 2       | 102        | 5        |
| 2       | 104        | 1        |
| 3       | 101        | 2        |
| 3       | 103        | 1        |
| 3       | 105        | 4        |
| 4       | 101        | 1        |
| 4       | 102        | 1        |
| 4       | 103        | 2        |
| 4       | 104        | 3        |
| 5       | 102        | 2        |
| 5       | 104        | 1        |
+---------+------------+----------+
```

ProductInfo table:

```
+------------+-------------+-------+
| product_id | category    | price |
+------------+-------------+-------+
| 101        | Electronics | 100   |
| 102        | Books       | 20    |
| 103        | Clothing    | 35    |
| 104        | Kitchen     | 50    |
| 105        | Sports      | 75    |
+------------+-------------+-------+
```

**Output:**

```
+-------------+-------------+-------------------+-------------------+----------------+
| product1_id | product2_id | product1_category | product2_category | customer_count |
+-------------+-------------+-------------------+-------------------+----------------+
| 101         | 102         | Electronics       | Books             | 3              |
| 101         | 103         | Electronics       | Clothing          | 3              |
| 102         | 104         | Books             | Kitchen           | 3              |
+-------------+-------------+-------------------+-------------------+----------------+
```

**Explanation:**

- **Product pair (101, 102):**

  - Purchased by users 1, 2, and 4 (3 customers)
  - Product 101 is in Electronics category
  - Product 102 is in Books category
- **Product pair (101, 103):**

  - Purchased by users 1, 3, and 4 (3 customers)
  - Product 101 is in Electronics category
  - Product 103 is in Clothing category
- **Product pair (102, 104):**

  - Purchased by users 2, 4, and 5 (3 customers)
  - Product 102 is in Books category
  - Product 104 is in Kitchen category

The result is ordered by customer\_count in descending order. For pairs with the same customer\_count, they are ordered by product1\_id and then product2\_id in ascending order.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
