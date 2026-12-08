---
id: "3657"
slug: "find-loyal-customers"
difficulty: "Medium"
category: "Database"
tags: []
ac_rate: 59.590429845904296
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-loyal-customers/"
leetcode_com_url: "https://leetcode.com/problems/find-loyal-customers/"
---

# 3657. 寻找忠实客户 / Find Loyal Customers

## 中文题目

表：`customer_transactions`

```
+------------------+---------+
| Column Name      | Type    | 
+------------------+---------+
| transaction_id   | int     |
| customer_id      | int     |
| transaction_date | date    |
| amount           | decimal |
| transaction_type | varchar |
+------------------+---------+
transaction_id 是这张表的唯一主键。
transaction_type 可以是 “purchase” 或 “refund”。
```

编写一个解决方案来查找 **忠实客户**。如果满足下述所有条件，可以认为该客户是 **忠实** 客户：

- 进行了 **至少** `3` 次购买交易。
- 活跃了 **至少** `30` 天。
- 他们的 **退款率** 少于 `20%`。

退款率是退款交易占交易总数（购买加退款）的比例，计算公式为退款交易数量除以总交易数量。

返回结果表以 `customer_id` **升序** 排序。

结果格式如下所示。

**示例：**

**输入：**

customer\_transactions 表：

```
+----------------+-------------+------------------+--------+------------------+
| transaction_id | customer_id | transaction_date | amount | transaction_type |
+----------------+-------------+------------------+--------+------------------+
| 1              | 101         | 2024-01-05       | 150.00 | purchase         |
| 2              | 101         | 2024-01-15       | 200.00 | purchase         |
| 3              | 101         | 2024-02-10       | 180.00 | purchase         |
| 4              | 101         | 2024-02-20       | 250.00 | purchase         |
| 5              | 102         | 2024-01-10       | 100.00 | purchase         |
| 6              | 102         | 2024-01-12       | 120.00 | purchase         |
| 7              | 102         | 2024-01-15       | 80.00  | refund           |
| 8              | 102         | 2024-01-18       | 90.00  | refund           |
| 9              | 102         | 2024-02-15       | 130.00 | purchase         |
| 10             | 103         | 2024-01-01       | 500.00 | purchase         |
| 11             | 103         | 2024-01-02       | 450.00 | purchase         |
| 12             | 103         | 2024-01-03       | 400.00 | purchase         |
| 13             | 104         | 2024-01-01       | 200.00 | purchase         |
| 14             | 104         | 2024-02-01       | 250.00 | purchase         |
| 15             | 104         | 2024-02-15       | 300.00 | purchase         |
| 16             | 104         | 2024-03-01       | 350.00 | purchase         |
| 17             | 104         | 2024-03-10       | 280.00 | purchase         |
| 18             | 104         | 2024-03-15       | 100.00 | refund           |
+----------------+-------------+------------------+--------+------------------+
```

**输出：**

```
+-------------+
| customer_id |
+-------------+
| 101         |
| 104         |
+-------------+
```

**解释：**

- **客户 101**:

  - 购买交易：4 (IDs: 1, 2, 3, 4)
  - 退款交易：0
  - 退款率：0/4 = 0%（少于 20%）
  - 活跃时期：1 月 5 日到 2 月 20 日 = 46 天（至少 30 天）
  - 符合忠诚客户条件
- **客户 102**:

  - 购买交易：3 (IDs: 5, 6, 9)
  - 退款交易：2 (IDs: 7, 8)
  - 退款率：2/5 = 40% (超过 20%)
  - 不符合忠诚客户条件
- **客户 103**:

  - 购买交易：3 (IDs: 10, 11, 12)
  - 退款交易：0
  - 退款率：0/3 = 0%（少于 20%）
  - 活跃时期：1 月 1 日到 1 月 3 日 = 2 天（少于 30 天）
  - 不符合忠诚客户条件
- **客户 104**:

  - 购买交易：5 (IDs: 13, 14, 15, 16, 17)
  - 退款交易：1 (ID: 18)
  - 退款率：1/6 = 16.67%（少于 20%）
  - 活跃时期：1 月 1 日到 3 月 15 日 = 73 天（至少 30 天）
  - 符合忠诚客户条件

结果表以 customer\_id 升序排序。

## English Statement

Table: `customer_transactions`

```
+------------------+---------+
| Column Name      | Type    | 
+------------------+---------+
| transaction_id   | int     |
| customer_id      | int     |
| transaction_date | date    |
| amount           | decimal |
| transaction_type | varchar |
+------------------+---------+
transaction_id is the unique identifier for this table.
transaction_type can be either 'purchase' or 'refund'.
```

Write a solution to find **loyal customers**. A customer is considered **loyal** if they meet ALL the following criteria:

- Made **at least** `3` purchase transactions.
- Have been active for **at least** `30` days.
- Their **refund rate** is less than `20%` .

*Refund rate* is the proportion of transactions that are refunds, calculated as the number of refund transactions divided by the total number of transactions (purchases plus refunds).

Return *the result table ordered by* `customer_id` *in **ascending** order*.

The result format is in the following example.

**Example:**

**Input:**

customer\_transactions table:

```
+----------------+-------------+------------------+--------+------------------+
| transaction_id | customer_id | transaction_date | amount | transaction_type |
+----------------+-------------+------------------+--------+------------------+
| 1              | 101         | 2024-01-05       | 150.00 | purchase         |
| 2              | 101         | 2024-01-15       | 200.00 | purchase         |
| 3              | 101         | 2024-02-10       | 180.00 | purchase         |
| 4              | 101         | 2024-02-20       | 250.00 | purchase         |
| 5              | 102         | 2024-01-10       | 100.00 | purchase         |
| 6              | 102         | 2024-01-12       | 120.00 | purchase         |
| 7              | 102         | 2024-01-15       | 80.00  | refund           |
| 8              | 102         | 2024-01-18       | 90.00  | refund           |
| 9              | 102         | 2024-02-15       | 130.00 | purchase         |
| 10             | 103         | 2024-01-01       | 500.00 | purchase         |
| 11             | 103         | 2024-01-02       | 450.00 | purchase         |
| 12             | 103         | 2024-01-03       | 400.00 | purchase         |
| 13             | 104         | 2024-01-01       | 200.00 | purchase         |
| 14             | 104         | 2024-02-01       | 250.00 | purchase         |
| 15             | 104         | 2024-02-15       | 300.00 | purchase         |
| 16             | 104         | 2024-03-01       | 350.00 | purchase         |
| 17             | 104         | 2024-03-10       | 280.00 | purchase         |
| 18             | 104         | 2024-03-15       | 100.00 | refund           |
+----------------+-------------+------------------+--------+------------------+
```

**Output:**

```
+-------------+
| customer_id |
+-------------+
| 101         |
| 104         |
+-------------+
```

**Explanation:**

- **Customer 101**:

  - Purchase transactions: 4 (IDs: 1, 2, 3, 4)
  - Refund transactions: 0
  - Refund rate: 0/4 = 0% (less than 20%)
  - Active period: Jan 5 to Feb 20 = 46 days (at least 30 days)
  - Qualifies as loyal
- **Customer 102**:

  - Purchase transactions: 3 (IDs: 5, 6, 9)
  - Refund transactions: 2 (IDs: 7, 8)
  - Refund rate: 2/5 = 40% (exceeds 20%)
  - Not loyal
- **Customer 103**:

  - Purchase transactions: 3 (IDs: 10, 11, 12)
  - Refund transactions: 0
  - Refund rate: 0/3 = 0% (less than 20%)
  - Active period: Jan 1 to Jan 3 = 2 days (less than 30 days)
  - Not loyal
- **Customer 104**:

  - Purchase transactions: 5 (IDs: 13, 14, 15, 16, 17)
  - Refund transactions: 1 (ID: 18)
  - Refund rate: 1/6 = 16.67% (less than 20%)
  - Active period: Jan 1 to Mar 15 = 73 days (at least 30 days)
  - Qualifies as loyal

The result table is ordered by customer\_id in ascending order.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
