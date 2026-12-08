---
id: "3374"
slug: "first-letter-capitalization-ii"
difficulty: "Hard"
category: "Database"
tags: ["database"]
ac_rate: 32.52069224981189
likes: 14
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/first-letter-capitalization-ii/"
leetcode_com_url: "https://leetcode.com/problems/first-letter-capitalization-ii/"
---

# 3374. 首字母大写 II / First Letter Capitalization II

## 中文题目

表：`user_content`

```
+--------------+---------+
| Column Name  | Type    |
+--------------+---------+
| content_id   | int     |
| content_text | varchar |
+--------------+---------+
content_id 是该表的唯一键。
每一行包含一个唯一的 ID 以及对应的文本内容。
```

**单词**是指不包含空格的极大非空字符序列。

编写一个解决方案，按照以下规则对 `content_text` 列中的文本进行转换，并对每个单词应用这些规则：

- 如果单词以一个**不是**英文字母的字符开头，则保持整个单词**不变**。
- 否则，如果单词由两个或更多非空的英文字母部分通过连字符 `-` 连接而成，则将**每个部分的首字母**转换为大写，并将**每个部分的其余字母**转换为小写。例如，`top-rated` 转换为 `Top-Rated`，`FR-ONT-end` 转换为 `Fr-Ont-End`。
- 否则，将单词的**首字母**转换为大写，并将其余所有**英文字母**转换为小写。所有特殊字符保持不变。

所有其他**格式**和**空格**必须保持**不变**。

返回*结果表，其中同时包含原始的 `content_text` 以及按照上述规则转换后的文本*。

结果格式如下例所示。

**示例：**

**输入：**

user\_content 表：

```
+------------+---------------------------------+
| content_id | content_text                    |
+------------+---------------------------------+
| 1          | hello world of SQL              |
| 2          | the QUICK-brown fox             |
| 3          | modern-day DATA science         |
| 4          | web-based FRONT-end development |
+------------+---------------------------------+
```

**输出：**

```
+------------+---------------------------------+---------------------------------+
| content_id | original_text                   | converted_text                  |
+------------+---------------------------------+---------------------------------+
| 1          | hello world of SQL              | Hello World Of Sql              |
| 2          | the QUICK-brown fox             | The Quick-Brown Fox             |
| 3          | modern-day DATA science         | Modern-Day Data Science         |
| 4          | web-based FRONT-end development | Web-Based Front-End Development |
+------------+---------------------------------+---------------------------------+
```

**解释：**

- 对于 content\_id = 1：

  - 将每个单词的首字母大写，得到 "Hello World Of Sql"。
- 对于 content\_id = 2：

  - 带连字符的单词 "QUICK-brown" 转换为 "Quick-Brown"。
  - 其他单词按照普通的大小写转换规则处理。
- 对于 content\_id = 3：

  - 带连字符的单词 "modern-day" 转换为 "Modern-Day"。
  - "DATA" 转换为 "Data"。
- 对于 content\_id = 4：

  - "web-based" 转换为 "Web-Based"。
  - "FRONT-end" 转换为 "Front-End"。

**提示：**

- `content_text` 仅包含英文字母、空格以及字符 `\`、`@`、`-`、`/`、`^` 和 `,`。

## English Statement

Table: `user_content`

```
+--------------+---------+
| Column Name  | Type    |
+--------------+---------+
| content_id   | int     |
| content_text | varchar |
+--------------+---------+
content_id is the unique key for this table.
Each row contains a unique ID and the corresponding text content.
```

A **word** is a maximal non-empty sequence of characters that does not contain a space.

Write a solution to transform the text in the `content_text` column by applying the following rules to each word:

- If the word starts with a character that is **not** an English letter, leave the entire word **unchanged**.
- Otherwise, if the word consists of two or more non-empty parts of English letters connected by hyphens `-`, convert the **first letter of each part** to uppercase and the **remaining letters of each part** to lowercase. For example, `top-rated` becomes `Top-Rated` and `FR-ONT-end` becomes `Fr-Ont-End`.
- Otherwise, convert the **first letter** of the word to uppercase and all **remaining English letters** to lowercase. Any special characters remain unchanged.

All other **formatting** and **spacing** must remain **unchanged**.

Return *the result table that includes both the original `content_text` and the modified text following the above rules*.

The result format is in the following example.

**Example:**

**Input:**

user\_content table:

```
+------------+---------------------------------+
| content_id | content_text                    |
+------------+---------------------------------+
| 1          | hello world of SQL              |
| 2          | the QUICK-brown fox             |
| 3          | modern-day DATA science         |
| 4          | web-based FRONT-end development |
+------------+---------------------------------+
```

**Output:**

```
+------------+---------------------------------+---------------------------------+
| content_id | original_text                   | converted_text                  |
+------------+---------------------------------+---------------------------------+
| 1          | hello world of SQL              | Hello World Of Sql              |
| 2          | the QUICK-brown fox             | The Quick-Brown Fox             |
| 3          | modern-day DATA science         | Modern-Day Data Science         |
| 4          | web-based FRONT-end development | Web-Based Front-End Development |
+------------+---------------------------------+---------------------------------+
```

**Explanation:**

- For content\_id = 1:

  - Each word's first letter is capitalized: "Hello World Of Sql".
- For content\_id = 2:

  - The hyphenated word "QUICK-brown" becomes "Quick-Brown".
  - Other words follow the normal capitalization rules.
- For content\_id = 3:

  - The hyphenated word "modern-day" becomes "Modern-Day".
  - "DATA" is converted to "Data".
- For content\_id = 4:

  - "web-based" becomes "Web-Based".
  - "FRONT-end" becomes "Front-End".

**Constraints:**

- `content_text` contains only English letters, spaces, and the characters `\`, `@`, `-`, `/`, `^`, and `,`.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
