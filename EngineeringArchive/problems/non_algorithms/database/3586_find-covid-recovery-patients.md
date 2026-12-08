---
id: "3586"
slug: "find-covid-recovery-patients"
difficulty: "Medium"
category: "Database"
tags: ["database"]
ac_rate: 44.05088550760788
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-covid-recovery-patients/"
leetcode_com_url: "https://leetcode.com/problems/find-covid-recovery-patients/"
---

# 3586. 寻找 COVID 康复患者 / Find COVID Recovery Patients

## 中文题目

表：`patients`

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| patient_id  | int     |
| patient_name| varchar |
| age         | int     |
+-------------+---------+
patient_id 是这张表的唯一主键。
每一行表示一个患者的信息。
```

表：`covid_tests`

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| test_id     | int     |
| patient_id  | int     |
| test_date   | date    |
| result      | varchar |
+-------------+---------+
test_id 是这张表的唯一主键。
每一行代表一个 COVID 检测结果。结果可以是阳性、阴性或不确定。
```

编写一个解决方案以找到从 COVID 中康复的患者——那些曾经检测呈阳性但后来检测呈阴性的患者。

- 患者如果 **至少有一次阳性** 检测结果后，在 **之后的日期** 至少有一次 **阴性** 检测结果，则被认为已康复。
- 计算从 **首次阳性检测** 结果到 **该阳性检测** 后的 **首次阴性检测结果** 之间的 **康复时间**（以天为单位）
- **仅包括** 同时具有阳性及阴性检测结果的患者

返回结果表以 `recovery_time` **升序** 排序，然后以 `patient_name` **升序** 排序。

结果格式如下所示。

**示例：**

**输入：**

patients 表：

```
+------------+--------------+-----+
| patient_id | patient_name | age |
+------------+--------------+-----+
| 1          | Alice Smith  | 28  |
| 2          | Bob Johnson  | 35  |
| 3          | Carol Davis  | 42  |
| 4          | David Wilson | 31  |
| 5          | Emma Brown   | 29  |
+------------+--------------+-----+
```

covid\_tests 表：

```
+---------+------------+------------+--------------+
| test_id | patient_id | test_date  | result       |
+---------+------------+------------+--------------+
| 1       | 1          | 2023-01-15 | Positive     |
| 2       | 1          | 2023-01-25 | Negative     |
| 3       | 2          | 2023-02-01 | Positive     |
| 4       | 2          | 2023-02-05 | Inconclusive |
| 5       | 2          | 2023-02-12 | Negative     |
| 6       | 3          | 2023-01-20 | Negative     |
| 7       | 3          | 2023-02-10 | Positive     |
| 8       | 3          | 2023-02-20 | Negative     |
| 9       | 4          | 2023-01-10 | Positive     |
| 10      | 4          | 2023-01-18 | Positive     |
| 11      | 5          | 2023-02-15 | Negative     |
| 12      | 5          | 2023-02-20 | Negative     |
+---------+------------+------------+--------------+
```

**输出：**

```
+------------+--------------+-----+---------------+
| patient_id | patient_name | age | recovery_time |
+------------+--------------+-----+---------------+
| 1          | Alice Smith  | 28  | 10            |
| 3          | Carol Davis  | 42  | 10            |
| 2          | Bob Johnson  | 35  | 11            |
+------------+--------------+-----+---------------+
```

**解释：**

- **Alice Smith (patient\_id = 1):**

  - 首次阳性检测：2023-01-15
  - 阳性检测后的首次阴性检测：2023-01-25
  - 康复时间：25 - 15 = 10 天
- **Bob Johnson (patient\_id = 2):**

  - 首次阳性检测：2023-02-01
  - 测试结果不明确：2023-02-05（忽略计算康复时间）
  - 阳性检测后的首次阴性检测：2023-02-12
  - 康复时间：12 - 1 = 11 天
- **Carol Davis (patient\_id = 3):**

  - 检测呈阴性：2023-01-20（在阳性检测前）
  - 首次阳性检测：2023-02-10
  - 阳性检测后的首次阴性检测：2023-02-20
  - 康复时间：20 - 10 = 10 天
- **没有包含的患者：**

  - David Wilson（patient\_id = 4）：只有阳性检测，之后没有阴性检测。
  - Emma Brown（patient\_id = 5）：只有阴性检测，从未有阳性检测。

输出表以 recovery\_time 升序排序，然后以 patient\_name 升序排序。

## English Statement

Table: `patients`

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| patient_id  | int     |
| patient_name| varchar |
| age         | int     |
+-------------+---------+
patient_id is the unique identifier for this table.
Each row contains information about a patient.
```

Table: `covid_tests`

```
+-------------+---------+
| Column Name | Type    |
+-------------+---------+
| test_id     | int     |
| patient_id  | int     |
| test_date   | date    |
| result      | varchar |
+-------------+---------+
test_id is the unique identifier for this table.
Each row represents a COVID test result. The result can be Positive, Negative, or Inconclusive.
```

Write a solution to find patients who have **recovered from COVID** - patients who tested positive but later tested negative.

- A patient is considered recovered if they have **at least one** **Positive** test followed by at least one **Negative** test on a **later date**
- Calculate the **recovery time** in days as the **difference** between the **first positive test** and the **first negative test** after that **positive test**
- **Only include** patients who have both positive and negative test results

Return *the result table ordered by* `recovery_time` *in **ascending** order, then by* `patient_name` *in **ascending** order*.

The result format is in the following example.

**Example:**

**Input:**

patients table:

```
+------------+--------------+-----+
| patient_id | patient_name | age |
+------------+--------------+-----+
| 1          | Alice Smith  | 28  |
| 2          | Bob Johnson  | 35  |
| 3          | Carol Davis  | 42  |
| 4          | David Wilson | 31  |
| 5          | Emma Brown   | 29  |
+------------+--------------+-----+
```

covid\_tests table:

```
+---------+------------+------------+--------------+
| test_id | patient_id | test_date  | result       |
+---------+------------+------------+--------------+
| 1       | 1          | 2023-01-15 | Positive     |
| 2       | 1          | 2023-01-25 | Negative     |
| 3       | 2          | 2023-02-01 | Positive     |
| 4       | 2          | 2023-02-05 | Inconclusive |
| 5       | 2          | 2023-02-12 | Negative     |
| 6       | 3          | 2023-01-20 | Negative     |
| 7       | 3          | 2023-02-10 | Positive     |
| 8       | 3          | 2023-02-20 | Negative     |
| 9       | 4          | 2023-01-10 | Positive     |
| 10      | 4          | 2023-01-18 | Positive     |
| 11      | 5          | 2023-02-15 | Negative     |
| 12      | 5          | 2023-02-20 | Negative     |
+---------+------------+------------+--------------+
```

**Output:**

```
+------------+--------------+-----+---------------+
| patient_id | patient_name | age | recovery_time |
+------------+--------------+-----+---------------+
| 1          | Alice Smith  | 28  | 10            |
| 3          | Carol Davis  | 42  | 10            |
| 2          | Bob Johnson  | 35  | 11            |
+------------+--------------+-----+---------------+
```

**Explanation:**

- **Alice Smith (patient\_id = 1):**

  - First positive test: 2023-01-15
  - First negative test after positive: 2023-01-25
  - Recovery time: 25 - 15 = 10 days
- **Bob Johnson (patient\_id = 2):**

  - First positive test: 2023-02-01
  - Inconclusive test on 2023-02-05 (ignored for recovery calculation)
  - First negative test after positive: 2023-02-12
  - Recovery time: 12 - 1 = 11 days
- **Carol Davis (patient\_id = 3):**

  - Had negative test on 2023-01-20 (before positive test)
  - First positive test: 2023-02-10
  - First negative test after positive: 2023-02-20
  - Recovery time: 20 - 10 = 10 days
- **Patients not included:**

  - David Wilson (patient\_id = 4): Only has positive tests, no negative test after positive
  - Emma Brown (patient\_id = 5): Only has negative tests, never tested positive

Output table is ordered by recovery\_time in ascending order, and then by patient\_name in ascending order.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
