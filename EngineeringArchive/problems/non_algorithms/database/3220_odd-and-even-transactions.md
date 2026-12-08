---
id: "3220"
slug: "odd-and-even-transactions"
difficulty: "Medium"
category: "Database"
tags: ["database"]
ac_rate: 65.80609505763461
likes: 7
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/odd-and-even-transactions/"
leetcode_com_url: "https://leetcode.com/problems/odd-and-even-transactions/"
---

# 3220. 奇数和偶数交易 / Odd and Even Transactions

## 中文题目

表：`transactions`

```
+------------------+------+
| Column Name      | Type | 
+------------------+------+
| transaction_id   | int  |
| amount           | int  |
| transaction_date | date |
+------------------+------+
transactions_id 列唯一标识了表中的每一行。
这张表的每一行包含交易 id，金额总和和交易日期。
```

编写一个解决方案来查找每天 **奇数** 交易金额和 **偶数** 交易金额的 **总和**。如果某天没有奇数或偶数交易，显示为 `0`。

返回结果表以 `transaction_date` **升序** 排序。

结果格式如下所示。

**示例：**

**输入：**

`transactions` 表：

```
+----------------+--------+------------------+
| transaction_id | amount | transaction_date |
+----------------+--------+------------------+
| 1              | 150    | 2024-07-01       |
| 2              | 200    | 2024-07-01       |
| 3              | 75     | 2024-07-01       |
| 4              | 300    | 2024-07-02       |
| 5              | 50     | 2024-07-02       |
| 6              | 120    | 2024-07-03       |
+----------------+--------+------------------+
  
```

**输出：**

```
+------------------+---------+----------+
| transaction_date | odd_sum | even_sum |
+------------------+---------+----------+
| 2024-07-01       | 75      | 350      |
| 2024-07-02       | 0       | 350      |
| 2024-07-03       | 0       | 120      |
+------------------+---------+----------+
  
```

**解释：**

- 对于交易日期：

  - 2024-07-01:

    - 奇数交易金额总和：75
    - 偶数交易金额总和：150 + 200 = 350
  - 2024-07-02:

    - 奇数交易金额总和：0
    - 偶数交易金额总和：300 + 50 = 350
  - 2024-07-03:

    - 奇数交易金额总和：0
    - 偶数交易金额总和：120

**注意：**输出表以 `transaction_date` 升序排序。

## English Statement

Table: `transactions`

```
+------------------+------+
| Column Name      | Type | 
+------------------+------+
| transaction_id   | int  |
| amount           | int  |
| transaction_date | date |
+------------------+------+
The transactions_id column uniquely identifies each row in this table.
Each row of this table contains the transaction id, amount and transaction date.
```

Write a solution to find the **sum of amounts** for **odd** and **even** transactions for each day. If there are no odd or even transactions for a specific date, display as `0`.

Return *the result table ordered by* `transaction_date` *in **ascending** order*.

The result format is in the following example.

**Example:**

**Input:**

`transactions` table:

```
+----------------+--------+------------------+
| transaction_id | amount | transaction_date |
+----------------+--------+------------------+
| 1              | 150    | 2024-07-01       |
| 2              | 200    | 2024-07-01       |
| 3              | 75     | 2024-07-01       |
| 4              | 300    | 2024-07-02       |
| 5              | 50     | 2024-07-02       |
| 6              | 120    | 2024-07-03       |
+----------------+--------+------------------+
  
```

**Output:**

```
+------------------+---------+----------+
| transaction_date | odd_sum | even_sum |
+------------------+---------+----------+
| 2024-07-01       | 75      | 350      |
| 2024-07-02       | 0       | 350      |
| 2024-07-03       | 0       | 120      |
+------------------+---------+----------+
  
```

**Explanation:**

- For transaction dates:

  - 2024-07-01:

    - Sum of amounts for odd transactions: 75
    - Sum of amounts for even transactions: 150 + 200 = 350
  - 2024-07-02:

    - Sum of amounts for odd transactions: 0
    - Sum of amounts for even transactions: 300 + 50 = 350
  - 2024-07-03:

    - Sum of amounts for odd transactions: 0
    - Sum of amounts for even transactions: 120

**Note:** The output table is ordered by `transaction_date` in ascending order.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
