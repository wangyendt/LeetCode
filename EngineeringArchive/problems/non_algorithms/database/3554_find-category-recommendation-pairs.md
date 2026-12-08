---
id: "3554"
slug: "find-category-recommendation-pairs"
difficulty: "Hard"
category: "Database"
tags: ["database"]
ac_rate: 60.17486338797814
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-category-recommendation-pairs/"
leetcode_com_url: "https://leetcode.com/problems/find-category-recommendation-pairs/"
---

# 3554. 查找类别推荐对 / Find Category Recommendation Pairs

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
每一行代表用户以特定数量购买的一种产品。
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
每一行表示一件商品的类别和价格。
```

亚马逊想要了解不同产品类别的购物模式。编写一个解决方案：

1. 查找所有 **类别对**（其中 `category1` < `category2`）
2. 对于 **每个类别对**，确定 **同时** 购买了两类别产品的 **不同用户** 数量

如果至少有 `3` 个不同的客户购买了两个类别的产品，则类别对被视为 **可报告的**。

返回可报告类别对的结果表以 **customer\_count** **降序** 排序，并且为了防止排序持平，以 **category1** 字典序 **升序** 排序，然后以 **category2 升序** 排序。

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
| 1       | 201        | 3        |
| 1       | 301        | 1        |
| 2       | 101        | 1        |
| 2       | 102        | 2        |
| 2       | 103        | 1        |
| 2       | 201        | 5        |
| 3       | 101        | 2        |
| 3       | 103        | 1        |
| 3       | 301        | 4        |
| 3       | 401        | 2        |
| 4       | 101        | 1        |
| 4       | 201        | 3        |
| 4       | 301        | 1        |
| 4       | 401        | 2        |
| 5       | 102        | 2        |
| 5       | 103        | 1        |
| 5       | 201        | 2        |
| 5       | 202        | 3        |
+---------+------------+----------+
```

ProductInfo 表：

```
+------------+-------------+-------+
| product_id | category    | price |
+------------+-------------+-------+
| 101        | Electronics | 100   |
| 102        | Books       | 20    |
| 103        | Books       | 35    |
| 201        | Clothing    | 45    |
| 202        | Clothing    | 60    |
| 301        | Sports      | 75    |
| 401        | Kitchen     | 50    |
+------------+-------------+-------+
```

**输出：**

```
+-------------+-------------+----------------+
| category1   | category2   | customer_count |
+-------------+-------------+----------------+
| Books       | Clothing    | 3              |
| Books       | Electronics | 3              |
| Clothing    | Electronics | 3              |
| Electronics | Sports      | 3              |
+-------------+-------------+----------------+
```

**解释：**

- **Books-Clothing**:

  - 用户 1 购买来自 Books (102) 和 Clothing (201) 的商品
  - 用户 2 购买来自 Books (102, 103) 和 Clothing (201) 的商品
  - 用户 5 购买来自 Books (102, 103) 和 Clothing (201, 202) 的商品
  - 共计：3 个用户购买同一类别的商品
- **Books-Electronics**:

  - 用户 1 购买来自 Books (102) 和 Electronics (101) 的商品
  - 用户 2 购买来自 Books (102, 103) 和 Electronics (101) 的商品
  - 用户 3 购买来自 Books (103) 和 Electronics (101) 的商品
  - 共计：3 个消费者购买同一类别的商品
- **Clothing-Electronics**:

  - 用户 1 购买来自 Clothing (201) 和 Electronics (101) 的商品
  - 用户 2 购买来自 Clothing (201) 和 Electronics (101) 的商品
  - 用户 4 购买来自 Clothing (201) 和 Electronics (101) 的商品
  - 共计：3 个消费者购买同一类别的商品
- **Electronics-Sports**:

  - 用户 1 购买来自 Electronics (101) 和 Sports (301) 的商品
  - 用户 3 购买来自 Electronics (101) 和 Sports (301) 的商品
  - 用户 4 购买来自 Electronics (101) 和 Sports (301) 的商品
  - 共计：3 个消费者购买同一类别的商品
- 其它类别对比如 Clothing-Sports（只有 2 个消费者：用户 1 和 4）和 Books-Kitchen（只有 1 个消费者：用户 3）共同的消费者少于 3 个，因此不包含在结果内。

结果按 customer\_count 降序排列。由于所有对都有相同的客户数量 3，它们按 category1（然后是 category2）升序排列。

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
(user_id, product_id) is the unique identifier for this table. 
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
product_id is the unique identifier for this table.
Each row assigns a category and price to a product.
```

Amazon wants to understand shopping patterns across product categories. Write a solution to:

1. Find all **category pairs** (where `category1` < `category2`)
2. For **each category pair**, determine the number of **unique** **customers** who purchased products from **both** categories

A category pair is considered **reportable** if at least `3` different customers have purchased products from both categories.

Return *the result table of reportable category pairs ordered by **customer\_count** in **descending** order, and in case of a tie, by **category1** in **ascending** order lexicographically, and then by **category2** in **ascending** order.*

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
| 1       | 201        | 3        |
| 1       | 301        | 1        |
| 2       | 101        | 1        |
| 2       | 102        | 2        |
| 2       | 103        | 1        |
| 2       | 201        | 5        |
| 3       | 101        | 2        |
| 3       | 103        | 1        |
| 3       | 301        | 4        |
| 3       | 401        | 2        |
| 4       | 101        | 1        |
| 4       | 201        | 3        |
| 4       | 301        | 1        |
| 4       | 401        | 2        |
| 5       | 102        | 2        |
| 5       | 103        | 1        |
| 5       | 201        | 2        |
| 5       | 202        | 3        |
+---------+------------+----------+
```

ProductInfo table:

```
+------------+-------------+-------+
| product_id | category    | price |
+------------+-------------+-------+
| 101        | Electronics | 100   |
| 102        | Books       | 20    |
| 103        | Books       | 35    |
| 201        | Clothing    | 45    |
| 202        | Clothing    | 60    |
| 301        | Sports      | 75    |
| 401        | Kitchen     | 50    |
+------------+-------------+-------+
```

**Output:**

```
+-------------+-------------+----------------+
| category1   | category2   | customer_count |
+-------------+-------------+----------------+
| Books       | Clothing    | 3              |
| Books       | Electronics | 3              |
| Clothing    | Electronics | 3              |
| Electronics | Sports      | 3              |
+-------------+-------------+----------------+
```

**Explanation:**

- **Books-Clothing**:

  - User 1 purchased products from Books (102) and Clothing (201)
  - User 2 purchased products from Books (102, 103) and Clothing (201)
  - User 5 purchased products from Books (102, 103) and Clothing (201, 202)
  - Total: 3 customers purchased from both categories
- **Books-Electronics**:

  - User 1 purchased products from Books (102) and Electronics (101)
  - User 2 purchased products from Books (102, 103) and Electronics (101)
  - User 3 purchased products from Books (103) and Electronics (101)
  - Total: 3 customers purchased from both categories
- **Clothing-Electronics**:

  - User 1 purchased products from Clothing (201) and Electronics (101)
  - User 2 purchased products from Clothing (201) and Electronics (101)
  - User 4 purchased products from Clothing (201) and Electronics (101)
  - Total: 3 customers purchased from both categories
- **Electronics-Sports**:

  - User 1 purchased products from Electronics (101) and Sports (301)
  - User 3 purchased products from Electronics (101) and Sports (301)
  - User 4 purchased products from Electronics (101) and Sports (301)
  - Total: 3 customers purchased from both categories
- Other category pairs like Clothing-Sports (only 2 customers: Users 1 and 4) and Books-Kitchen (only 1 customer: User 3) have fewer than 3 shared customers and are not included in the result.

The result is ordered by customer\_count in descending order. Since all pairs have the same customer\_count of 3, they are ordered by category1 (then category2) in ascending order.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
