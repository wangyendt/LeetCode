---
id: "3451"
slug: "find-invalid-ip-addresses"
difficulty: "Hard"
category: "Database"
tags: ["database"]
ac_rate: 54.52589773291412
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-invalid-ip-addresses/"
leetcode_com_url: "https://leetcode.com/problems/find-invalid-ip-addresses/"
---

# 3451. 查找无效的 IP 地址 / Find Invalid IP Addresses

## 中文题目

表：`logs`

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| log_id      | int     |
| ip          | varchar |
| status_code | int     |
+-------------+---------+
log_id 是这张表的唯一主键。
每一行包含服务器访问日志信息，包括 IP 地址和 HTTP 状态码。
```

编写一个解决方案来查找 **无效的 IP 地址**。每个 IP 地址中的八位字节包含 `1` 到 `3` 位数字。一个 IPv4 地址如果满足以下任何条件之一，则无效：

- 任何 8 位字节中包含 **大于** `255` 的数字
- 任何 8 位字节中含有 **前导零**（如 `01.02.03.04`）
- **少于或多于** `4` 个 8 位字节

返回结果表分别以 `invalid_count`，`ip` **降序** 排序。

结果格式如下所示。

**示例：**

**输入：**

logs 表：

```
+--------+---------------+-------------+
| log_id | ip            | status_code | 
+--------+---------------+-------------+
| 1      | 192.168.1.1   | 200         | 
| 2      | 256.1.2.3     | 404         | 
| 3      | 192.168.001.1 | 200         | 
| 4      | 192.168.1.1   | 200         | 
| 5      | 192.168.1     | 500         | 
| 6      | 256.1.2.3     | 404         | 
| 7      | 192.168.001.1 | 200         | 
+--------+---------------+-------------+
```

**输出：**

```
+---------------+--------------+
| ip            | invalid_count|
+---------------+--------------+
| 256.1.2.3     | 2            |
| 192.168.001.1 | 2            |
| 192.168.1     | 1            |
+---------------+--------------+
```

**解释：**

- 256.1.2.3 是无效的，因为 256 > 255
- 192.168.001.1 是无效的，因为有前导零
- 192.168.1 是非法的，因为只有 3 个 8 位字节

输出表分别以 `invalid_count`，`ip` 降序排序。

## English Statement

Table: `  logs `

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| log_id      | int     |
| ip          | varchar |
| status_code | int     |
+-------------+---------+
log_id is the unique key for this table.
Each row contains server access log information including IP address and HTTP status code.
```

Write a solution to find **invalid IP addresses**. Each octet in an IP address contains between `1` and `3` digits. An IPv4 address is invalid if it meets any of these conditions:

- Contains a number **greater than** `255` in any octet.
- Has **leading zeros** in any octet (for example, `01.02.03.04`).
- Has **fewer or more** than `4` octets.

Return *the result table* *ordered by* `invalid_count`, `ip` *in **descending** order respectively*.

The result format is in the following example.

**Example:**

**Input:**

logs table:

```
+--------+---------------+-------------+
| log_id | ip            | status_code | 
+--------+---------------+-------------+
| 1      | 192.168.1.1   | 200         | 
| 2      | 256.1.2.3     | 404         | 
| 3      | 192.168.001.1 | 200         | 
| 4      | 192.168.1.1   | 200         | 
| 5      | 192.168.1     | 500         | 
| 6      | 256.1.2.3     | 404         | 
| 7      | 192.168.001.1 | 200         | 
+--------+---------------+-------------+
```

**Output:**

```
+---------------+--------------+
| ip            | invalid_count|
+---------------+--------------+
| 256.1.2.3     | 2            |
| 192.168.001.1 | 2            |
| 192.168.1     | 1            |
+---------------+--------------+
```

**Explanation:**

- 256.1.2.3 is invalid because 256 > 255
- 192.168.001.1 is invalid because of leading zeros
- 192.168.1 is invalid because it has only 3 octets

The output table is ordered by invalid\_count, ip in descending order respectively.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
