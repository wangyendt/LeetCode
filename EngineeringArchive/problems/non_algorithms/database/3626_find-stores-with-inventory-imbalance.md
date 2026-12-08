---
id: "3626"
slug: "find-stores-with-inventory-imbalance"
difficulty: "Medium"
category: "Database"
tags: []
ac_rate: 49.70146553283879
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-stores-with-inventory-imbalance/"
leetcode_com_url: "https://leetcode.com/problems/find-stores-with-inventory-imbalance/"
---

# 3626. 查找库存不平衡的店铺 / Find Stores with Inventory Imbalance

## 中文题目

表：`stores`

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| store_id    | int     |
| store_name  | varchar |
| location    | varchar |
+-------------+---------+
store_id 是这张表的唯一主键。
每一行包含有关商店及其位置的信息。
```

表：`inventory`

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| inventory_id| int     |
| store_id    | int     |
| product_name| varchar |
| quantity    | int     |
| price       | decimal |
+-------------+---------+
inventory_id 是这张表的唯一主键。
每一行代表特定商店中某一特定产品的库存情况。
```

编写一个解决方案来查找库存不平衡的商店 - 即最贵商品的库存比最便宜商品少的商店。

- 对于每个商店，识别 **最贵的商品**（最高价格）及其数量，如果有多个最贵的商品则选取数量最多的一个。
- 对于每个商店，识别 **最便宜的商品**（最低价格）及其数量，如果有多个最便宜的物品则选取数量最多的一个。
- 如果最贵商品的数量 **少于** 最便宜商品的数量，则商店存在库存不平衡。
- 按（最便宜商品的数量/最贵商品的数量）计算 **不平衡比**。
- 不平衡比 **舍入到 2 位** 小数
- 结果只包含 **至少有** `3` **个不同商品** 的店铺

返回结果表以不平衡比率降序排列，然后按商店名称升序排列。

结果格式如下所示。

**示例：**

**输入：**

stores 表：

```
+----------+----------------+-------------+
| store_id | store_name     | location    |
+----------+----------------+-------------+
| 1        | Downtown Tech  | New York    |
| 2        | Suburb Mall    | Chicago     |
| 3        | City Center    | Los Angeles |
| 4        | Corner Shop    | Miami       |
| 5        | Plaza Store    | Seattle     |
+----------+----------------+-------------+
```

inventory 表：

```
+--------------+----------+--------------+----------+--------+
| inventory_id | store_id | product_name | quantity | price  |
+--------------+----------+--------------+----------+--------+
| 1            | 1        | Laptop       | 5        | 999.99 |
| 2            | 1        | Mouse        | 50       | 19.99  |
| 3            | 1        | Keyboard     | 25       | 79.99  |
| 4            | 1        | Monitor      | 15       | 299.99 |
| 5            | 2        | Phone        | 3        | 699.99 |
| 6            | 2        | Charger      | 100      | 25.99  |
| 7            | 2        | Case         | 75       | 15.99  |
| 8            | 2        | Headphones   | 20       | 149.99 |
| 9            | 3        | Tablet       | 2        | 499.99 |
| 10           | 3        | Stylus       | 80       | 29.99  |
| 11           | 3        | Cover        | 60       | 39.99  |
| 12           | 4        | Watch        | 10       | 299.99 |
| 13           | 4        | Band         | 25       | 49.99  |
| 14           | 5        | Camera       | 8        | 599.99 |
| 15           | 5        | Lens         | 12       | 199.99 |
+--------------+----------+--------------+----------+--------+
```

**输出：**

```
+----------+----------------+-------------+------------------+--------------------+------------------+
| store_id | store_name     | location    | most_exp_product | cheapest_product   | imbalance_ratio  |
+----------+----------------+-------------+------------------+--------------------+------------------+
| 3        | City Center    | Los Angeles | Tablet           | Stylus             | 40.00            |
| 2        | Suburb Mall    | Chicago     | Phone            | Case               | 25.00            |
| 1        | Downtown Tech  | New York    | Laptop           | Mouse              | 10.00            |
+----------+----------------+-------------+------------------+--------------------+------------------+
```

**解释：**

- **Downtown Tech (store\_id = 1)：**

  - 最贵的商品：笔记本（$999.99）数量为 5
  - 最便宜的商品：鼠标（$19.99）数量为 50
  - 库存不平衡：5 < 50（贵的商品的库存更少）
  - 不平衡比：50 / 5 = 10.00
  - 有 4 件商品（≥ 3），所以满足要求
- **Suburb Mall (store\_id = 2)：**

  - 最贵的商品：手机（$699.99）数量为 3
  - 最便宜的商品：保护壳（$15.99）数量为75
  - 库存不平衡：3 < 75（贵的商品的库存更少）
  - 不平衡比：75 / 3 = 25.00
  - 有 4 件商品（≥ 3），所以满足要求
- **City Center (store\_id = 3)：**

  - 最贵的商品：平板电脑（$499.99）数量为 2
  - 最便宜的商品：触控笔（$29.99）数量为 80
  - 不平衡比：2 < 80（贵的商品的库存更少）
  - 不平衡比：80 / 2 = 40.00
  - 有 3 件商品（≥ 3），所以满足要求
- **未包含的商店：**

  - Corner Shop（store\_id = 4）：只有两件商品（手表，手环）- 不满足最少 3 件商品的要求
  - Plaza Store（store\_id = 5）：只有两件商品（相机，镜头）- 不满足最少 3 件商品的要求

结果表按不平衡比降序排序，然后以商店名升序排序。

## English Statement

Table: `stores`

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| store_id    | int     |
| store_name  | varchar |
| location    | varchar |
+-------------+---------+
store_id is the unique identifier for this table.
Each row contains information about a store and its location.
```

Table: `inventory`

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| inventory_id| int     |
| store_id    | int     |
| product_name| varchar |
| quantity    | int     |
| price       | decimal |
+-------------+---------+
inventory_id is the unique identifier for this table.
Each row represents the inventory of a specific product at a specific store.
```

Write a solution to find stores that have **inventory imbalance** - stores where the most expensive product has lower stock than the cheapest product.

- For each store, identify the **most expensive product** (highest price) and its quantity
- For each store, identify the **cheapest product** (lowest price) and its quantity
- A store has inventory imbalance if the most expensive product's quantity is **less than** the cheapest product's quantity
- Calculate the **imbalance ratio** as (cheapest\_quantity / most\_expensive\_quantity)
- **Round** the imbalance ratio to **2** decimal places
- Only include stores that have **at least** `3` **different products**

Return *the result table ordered by imbalance ratio in **descending** order, then by store name in **ascending** order*.

The result format is in the following example.

**Example:**

**Input:**

stores table:

```
+----------+----------------+-------------+
| store_id | store_name     | location    |
+----------+----------------+-------------+
| 1        | Downtown Tech  | New York    |
| 2        | Suburb Mall    | Chicago     |
| 3        | City Center    | Los Angeles |
| 4        | Corner Shop    | Miami       |
| 5        | Plaza Store    | Seattle     |
+----------+----------------+-------------+
```

inventory table:

```
+--------------+----------+--------------+----------+--------+
| inventory_id | store_id | product_name | quantity | price  |
+--------------+----------+--------------+----------+--------+
| 1            | 1        | Laptop       | 5        | 999.99 |
| 2            | 1        | Mouse        | 50       | 19.99  |
| 3            | 1        | Keyboard     | 25       | 79.99  |
| 4            | 1        | Monitor      | 15       | 299.99 |
| 5            | 2        | Phone        | 3        | 699.99 |
| 6            | 2        | Charger      | 100      | 25.99  |
| 7            | 2        | Case         | 75       | 15.99  |
| 8            | 2        | Headphones   | 20       | 149.99 |
| 9            | 3        | Tablet       | 2        | 499.99 |
| 10           | 3        | Stylus       | 80       | 29.99  |
| 11           | 3        | Cover        | 60       | 39.99  |
| 12           | 4        | Watch        | 10       | 299.99 |
| 13           | 4        | Band         | 25       | 49.99  |
| 14           | 5        | Camera       | 8        | 599.99 |
| 15           | 5        | Lens         | 12       | 199.99 |
+--------------+----------+--------------+----------+--------+
```

**Output:**

```
+----------+----------------+-------------+------------------+--------------------+------------------+
| store_id | store_name     | location    | most_exp_product | cheapest_product   | imbalance_ratio  |
+----------+----------------+-------------+------------------+--------------------+------------------+
| 3        | City Center    | Los Angeles | Tablet           | Stylus             | 40.00            |
| 2        | Suburb Mall    | Chicago     | Phone            | Case               | 25.00            |
| 1        | Downtown Tech  | New York    | Laptop           | Mouse              | 10.00            |
+----------+----------------+-------------+------------------+--------------------+------------------+
```

**Explanation:**

- **Downtown Tech (store\_id = 1):**

  - Most expensive product: Laptop ($999.99) with quantity 5
  - Cheapest product: Mouse ($19.99) with quantity 50
  - Inventory imbalance: 5 < 50 (expensive product has lower stock)
  - Imbalance ratio: 50 / 5 = 10.00
  - Has 4 products (≥ 3), so qualifies
- **Suburb Mall (store\_id = 2):**

  - Most expensive product: Phone ($699.99) with quantity 3
  - Cheapest product: Case ($15.99) with quantity 75
  - Inventory imbalance: 3 < 75 (expensive product has lower stock)
  - Imbalance ratio: 75 / 3 = 25.00
  - Has 4 products (≥ 3), so qualifies
- **City Center (store\_id = 3):**

  - Most expensive product: Tablet ($499.99) with quantity 2
  - Cheapest product: Stylus ($29.99) with quantity 80
  - Inventory imbalance: 2 < 80 (expensive product has lower stock)
  - Imbalance ratio: 80 / 2 = 40.00
  - Has 3 products (≥ 3), so qualifies
- **Stores not included:**

  - Corner Shop (store\_id = 4): Only has 2 products (Watch, Band) - doesn't meet minimum 3 products requirement
  - Plaza Store (store\_id = 5): Only has 2 products (Camera, Lens) - doesn't meet minimum 3 products requirement

The Results table is ordered by imbalance ratio in descending order, then by store name in ascending order

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
