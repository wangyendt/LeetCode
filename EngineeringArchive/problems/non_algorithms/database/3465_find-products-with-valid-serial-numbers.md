---
id: "3465"
slug: "find-products-with-valid-serial-numbers"
difficulty: "Easy"
category: "Database"
tags: ["database"]
ac_rate: 32.70631792666906
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-products-with-valid-serial-numbers/"
leetcode_com_url: "https://leetcode.com/problems/find-products-with-valid-serial-numbers/"
---

# 3465. 查找具有有效序列号的产品 / Find Products with Valid Serial Numbers

## 中文题目

表：`products`

```
+--------------+------------+
| Column Name  | Type       |
+--------------+------------+
| product_id   | int        |
| product_name | varchar    |
| description  | varchar    |
+--------------+------------+
(product_id) 是这张表的唯一主键。
这张表的每一行表示一个产品的唯一 ID，名字和描述。
```

编写一个解决方案来找到所有描述中 **包含一个有效序列号** 模式的产品。一个有效序列号符合下述规则：

- 以 **SN** 字母开头（区分大小写）。
- 后面有恰好 `4` 位数字。
- 接着是一个短横（-）， 短横后面还有另一组 `4` **位数字**
- 序列号必须在描述内（可能不在描述的开头）

返回结果表以 `product_id` **升序** 排序。

结果格式如下所示。

**示例：**

**输入：**

products 表：

```
+------------+--------------+------------------------------------------------------+
| product_id | product_name | description                                          |
+------------+--------------+------------------------------------------------------+
| 1          | Widget A     | This is a sample product with SN1234-5678            |
| 2          | Widget B     | A product with serial SN9876-1234 in the description |
| 3          | Widget C     | Product SN1234-56789 is available now                |
| 4          | Widget D     | No serial number here                                |
| 5          | Widget E     | Check out SN4321-8765 in this description            |
+------------+--------------+------------------------------------------------------+
    
```

**输出：**

```
+------------+--------------+------------------------------------------------------+
| product_id | product_name | description                                          |
+------------+--------------+------------------------------------------------------+
| 1          | Widget A     | This is a sample product with SN1234-5678            |
| 2          | Widget B     | A product with serial SN9876-1234 in the description |
| 5          | Widget E     | Check out SN4321-8765 in this description            |
+------------+--------------+------------------------------------------------------+
    
```

**解释：**

- **产品 1：**有效的序列号 SN1234-5678
- **产品 2：**有效的序列号 SN9876-1234
- **产品 3：**无效的序列号 SN1234-56789（短横后包含 5 位数字）
- **产品 4：**描述中没有序列号
- **产品 5：**有效的序列号 SN4321-8765

结果表以 product\_id 升序排序。

## English Statement

Table: `products`

```
+--------------+------------+
| Column Name  | Type       |
+--------------+------------+
| product_id   | int        |
| product_name | varchar    |
| description  | varchar    |
+--------------+------------+
(product_id) is the unique key for this table.
Each row in the table represents a product with its unique ID, name, and description.
```

Write a solution to find all products whose description **contains a valid serial number** pattern. A valid serial number follows these rules:

- It starts with the letters **SN** (case-sensitive).
- Followed by exactly `4` digits.
- It must have a hyphen (-) **followed by exactly** `4` digits.
- The serial number must be within the description (it may not necessarily start at the beginning).

Return *the result table ordered by* `product_id` *in **ascending** order*.

The result format is in the following example.

**Example:**

**Input:**

products table:

```
+------------+--------------+------------------------------------------------------+
| product_id | product_name | description                                          |
+------------+--------------+------------------------------------------------------+
| 1          | Widget A     | This is a sample product with SN1234-5678            |
| 2          | Widget B     | A product with serial SN9876-1234 in the description |
| 3          | Widget C     | Product SN1234-56789 is available now                |
| 4          | Widget D     | No serial number here                                |
| 5          | Widget E     | Check out SN4321-8765 in this description            |
+------------+--------------+------------------------------------------------------+
    
```

**Output:**

```
+------------+--------------+------------------------------------------------------+
| product_id | product_name | description                                          |
+------------+--------------+------------------------------------------------------+
| 1          | Widget A     | This is a sample product with SN1234-5678            |
| 2          | Widget B     | A product with serial SN9876-1234 in the description |
| 5          | Widget E     | Check out SN4321-8765 in this description            |
+------------+--------------+------------------------------------------------------+
    
```

**Explanation:**

- **Product 1:** Valid serial number SN1234-5678
- **Product 2:** Valid serial number SN9876-1234
- **Product 3:** Invalid serial number SN1234-56789 (contains 5 digits after the hyphen)
- **Product 4:** No serial number in the description
- **Product 5:** Valid serial number SN4321-8765

The result table is ordered by product\_id in ascending order.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
