---
id: "1070"
slug: "product-sales-analysis-iii"
difficulty: "Medium"
category: "Database"
tags: ["database"]
ac_rate: 46.98831535027937
likes: 69
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/product-sales-analysis-iii/"
leetcode_com_url: "https://leetcode.com/problems/product-sales-analysis-iii/"
---

# 1070. 产品销售分析 III / Product Sales Analysis III

## 中文题目

销售表 `Sales`：

```
+-------------+-------+
| Column Name | Type  |
+-------------+-------+
| sale_id     | int   |
| product_id  | int   |
| year        | int   |
| quantity    | int   |
| price       | int   |
+-------------+-------+
(sale_id, year) 是这张表的主键（具有唯一值的列的组合）。
这张表的每一行都表示：编号 product_id 的产品在某一年的销售额。
一个产品可能在同一年内有多个销售条目。
请注意，价格是按每单位计的。
```

编写解决方案，选出每个售出过的产品 **第一年** 销售的 **产品 id**、**年份**、**数量** 和 **价格**。

- 对每个 `product_id`，找到其在Sales表中首次出现的最早年份。
- 返回该产品在该年度的 **所有** 销售条目。

返回一张有这些列的表：**product\_id**，**first\_year**，**quantity** 和 **price**。

结果表中的条目可以按 **任意顺序** 排列。

**示例 1：**

```
输入：
Sales 表：
+---------+------------+------+----------+-------+
| sale_id | product_id | year | quantity | price |
+---------+------------+------+----------+-------+ 
| 1       | 100        | 2008 | 10       | 5000  |
| 2       | 100        | 2009 | 12       | 5000  |
| 7       | 200        | 2011 | 15       | 9000  |
+---------+------------+------+----------+-------+
输出：
+------------+------------+----------+-------+
| product_id | first_year | quantity | price |
+------------+------------+----------+-------+ 
| 100        | 2008       | 10       | 5000  |
| 200        | 2011       | 15       | 9000  |
+------------+------------+----------+-------+
```

## English Statement

Table: `Sales`

```
+-------------+-------+
| Column Name | Type  |
+-------------+-------+
| sale_id     | int   |
| product_id  | int   |
| year        | int   |
| quantity    | int   |
| price       | int   |
+-------------+-------+
(sale_id, year) is the primary key (combination of columns with unique values) of this table.
Each row records a sale of a product in a given year.
A product may have multiple sales entries in the same year.
Note that the per-unit price.

```

Write a solution to find all sales that occurred in the **first year** each product was sold.

- For each `product_id`, identify the earliest `year` it appears in the `Sales` table.
- Return **all** sales entries for that product in that year.

Return a table with the following columns: **product\_id**, **first\_year**, **quantity,** and **price**.  
 Return the result in any order.

**Example 1:**

```
Input: 
Sales table:
+---------+------------+------+----------+-------+
| sale_id | product_id | year | quantity | price |
+---------+------------+------+----------+-------+ 
| 1       | 100        | 2008 | 10       | 5000  |
| 2       | 100        | 2009 | 12       | 5000  |
| 7       | 200        | 2011 | 15       | 9000  |
+---------+------------+------+----------+-------+

Output: 
+------------+------------+----------+-------+
| product_id | first_year | quantity | price |
+------------+------------+----------+-------+ 
| 100        | 2008       | 10       | 5000  |
| 200        | 2011       | 15       | 9000  |
+------------+------------+----------+-------+
```

## Hints

_No hints available._

## Similar Questions

- [产品销售分析 II](https://leetcode.cn/problems/product-sales-analysis-ii/) (Easy)
- [产品销售分析 IV](https://leetcode.cn/problems/product-sales-analysis-iv/) (Medium)
- [产品销售分析Ⅴ](https://leetcode.cn/problems/product-sales-analysis-v/) (Easy)

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
