---
id: "3475"
slug: "dna-pattern-recognition"
difficulty: "Medium"
category: "Database"
tags: ["database"]
ac_rate: 76.08212147134303
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/dna-pattern-recognition/"
leetcode_com_url: "https://leetcode.com/problems/dna-pattern-recognition/"
---

# 3475. DNA 模式识别 / DNA Pattern Recognition 

## 中文题目

表：`Samples`

```
+----------------+---------+
| Column Name    | Type    | 
+----------------+---------+
| sample_id      | int     |
| dna_sequence   | varchar |
| species        | varchar |
+----------------+---------+
sample_id 是这张表的唯一主键。
每一行包含一个 DNA 序列以一个字符（A，T，G，C）组成的字符串表示以及它所采集自的物种。
```

生物学家正在研究 DNA 序列中的基本模式。编写一个解决方案以识别具有以下模式的 `sample_id`：

- 以 **ATG** **开头** 的序列（一个常见的 **起始密码子**）
- 以 **TAA**，**TAG** 或 **TGA** **结尾** 的序列（终止密码子）
- 包含基序 **ATAT** 的序列（一个简单重复模式）
- 有 **至少** `3` **个连续** **G** 的序列（如 **GGG** 或 **GGGG**）

返回结果表以 sample\_id **升序** 排序*。*

结果格式如下所示。

**示例：**

**输入：**

Samples 表：

```
+-----------+------------------+-----------+
| sample_id | dna_sequence     | species   |
+-----------+------------------+-----------+
| 1         | ATGCTAGCTAGCTAA  | Human     |
| 2         | GGGTCAATCATC     | Human     |
| 3         | ATATATCGTAGCTA   | Human     |
| 4         | ATGGGGTCATCATAA  | Mouse     |
| 5         | TCAGTCAGTCAG     | Mouse     |
| 6         | ATATCGCGCTAG     | Zebrafish |
| 7         | CGTATGCGTCGTA    | Zebrafish |
+-----------+------------------+-----------+
```

**输出：**

```
+-----------+------------------+-------------+-------------+------------+------------+------------+
| sample_id | dna_sequence     | species     | has_start   | has_stop   | has_atat   | has_ggg    |
+-----------+------------------+-------------+-------------+------------+------------+------------+
| 1         | ATGCTAGCTAGCTAA  | Human       | 1           | 1          | 0          | 0          |
| 2         | GGGTCAATCATC     | Human       | 0           | 0          | 0          | 1          |
| 3         | ATATATCGTAGCTA   | Human       | 0           | 0          | 1          | 0          |
| 4         | ATGGGGTCATCATAA  | Mouse       | 1           | 1          | 0          | 1          |
| 5         | TCAGTCAGTCAG     | Mouse       | 0           | 0          | 0          | 0          |
| 6         | ATATCGCGCTAG     | Zebrafish   | 0           | 1          | 1          | 0          |
| 7         | CGTATGCGTCGTA    | Zebrafish   | 0           | 0          | 0          | 0          |
+-----------+------------------+-------------+-------------+------------+------------+------------+
```

**解释：**

- 样本 1（ATGCTAGCTAGCTAA）：

  - 以 ATG 开头（has\_start = 1）
  - 以 TAA 结尾（has\_stop = 1）
  - 不包含 ATAT（has\_atat = 0）
  - 不包含至少 3 个连续 ‘G’（has\_ggg = 0）
- 样本 2（GGGTCAATCATC）：

  - 不以 ATG 开头（has\_start = 0）
  - 不以 TAA，TAG 或 TGA 结尾（has\_stop = 0）
  - 不包含 ATAT（has\_atat = 0）
  - 包含 GGG（has\_ggg = 1）
- 样本 3（ATATATCGTAGCTA）：

  - 不以 ATG 开头（has\_start = 0）
  - 不以 TAA，TAG 或 TGA 结尾（has\_stop = 0）
  - 包含 ATAT（has\_atat = 1）
  - 不包含至少 3 个连续 ‘G’（has\_ggg = 0）
- 样本 4（ATGGGGTCATCATAA）：

  - 以 ATG 开头（has\_start = 1）
  - 以 TAA 结尾（has\_stop = 1）
  - 不包含 ATAT（has\_atat = 0）
  - 包含 GGGG（has\_ggg = 1）
- 样本 5（TCAGTCAGTCAG）：

  - 不匹配任何模式（所有字段 = 0）
- 样本 6（ATATCGCGCTAG）：

  - 不以 ATG 开头（has\_start = 0）
  - 以 TAG 结尾（has\_stop = 1）
  - 包含 ATAT（has\_atat = 1）
  - 不包含至少 3 个连续 ‘G’（has\_ggg = 0）
- 样本 7（CGTATGCGTCGTA）：

  - 不以 ATG 开头（has\_start = 0）
  - 不以 TAA，TAG 或 TGA 结尾（has\_stop = 0）
  - 不包含 ATAT（has\_atat = 0）
  - 不包含至少 3 个连续 ‘G’（has\_ggg = 0）

**注意：**

- 结果以 sample\_id 升序排序
- 对于每个模式，1 表示该模式存在，0 表示不存在

## English Statement

Table: `Samples`

```
+----------------+---------+
| Column Name    | Type    | 
+----------------+---------+
| sample_id      | int     |
| dna_sequence   | varchar |
| species        | varchar |
+----------------+---------+
sample_id is the unique key for this table.
Each row contains a DNA sequence represented as a string of characters (A, T, G, C) and the species it was collected from.
```

Biologists are studying basic patterns in DNA sequences. Write a solution to identify `sample_id` with the following patterns:

- Sequences that **start** with **ATG** (a common **start codon**)
- Sequences that **end** with either **TAA**, **TAG**, or **TGA** (**stop codons**)
- Sequences containing the motif **ATAT** (a simple repeated pattern)
- Sequences that have **at least** `3` **consecutive** **G** (like **GGG** or **GGGG**)

Return *the result table ordered by* *sample\_id in **ascending** order*.

The result format is in the following example.

**Example:**

**Input:**

Samples table:

```
+-----------+------------------+-----------+
| sample_id | dna_sequence     | species   |
+-----------+------------------+-----------+
| 1         | ATGCTAGCTAGCTAA  | Human     |
| 2         | GGGTCAATCATC     | Human     |
| 3         | ATATATCGTAGCTA   | Human     |
| 4         | ATGGGGTCATCATAA  | Mouse     |
| 5         | TCAGTCAGTCAG     | Mouse     |
| 6         | ATATCGCGCTAG     | Zebrafish |
| 7         | CGTATGCGTCGTA    | Zebrafish |
+-----------+------------------+-----------+
```

**Output:**

```
+-----------+------------------+-------------+-------------+------------+------------+------------+
| sample_id | dna_sequence     | species     | has_start   | has_stop   | has_atat   | has_ggg    |
+-----------+------------------+-------------+-------------+------------+------------+------------+
| 1         | ATGCTAGCTAGCTAA  | Human       | 1           | 1          | 0          | 0          |
| 2         | GGGTCAATCATC     | Human       | 0           | 0          | 0          | 1          |
| 3         | ATATATCGTAGCTA   | Human       | 0           | 0          | 1          | 0          |
| 4         | ATGGGGTCATCATAA  | Mouse       | 1           | 1          | 0          | 1          |
| 5         | TCAGTCAGTCAG     | Mouse       | 0           | 0          | 0          | 0          |
| 6         | ATATCGCGCTAG     | Zebrafish   | 0           | 1          | 1          | 0          |
| 7         | CGTATGCGTCGTA    | Zebrafish   | 0           | 0          | 0          | 0          |
+-----------+------------------+-------------+-------------+------------+------------+------------+
```

**Explanation:**

- Sample 1 (ATGCTAGCTAGCTAA):

  - Starts with ATG (has\_start = 1)
  - Ends with TAA (has\_stop = 1)
  - Does not contain ATAT (has\_atat = 0)
  - Does not contain at least 3 consecutive 'G's (has\_ggg = 0)
- Sample 2 (GGGTCAATCATC):

  - Does not start with ATG (has\_start = 0)
  - Does not end with TAA, TAG, or TGA (has\_stop = 0)
  - Does not contain ATAT (has\_atat = 0)
  - Contains GGG (has\_ggg = 1)
- Sample 3 (ATATATCGTAGCTA):

  - Does not start with ATG (has\_start = 0)
  - Does not end with TAA, TAG, or TGA (has\_stop = 0)
  - Contains ATAT (has\_atat = 1)
  - Does not contain at least 3 consecutive 'G's (has\_ggg = 0)
- Sample 4 (ATGGGGTCATCATAA):

  - Starts with ATG (has\_start = 1)
  - Ends with TAA (has\_stop = 1)
  - Does not contain ATAT (has\_atat = 0)
  - Contains GGGG (has\_ggg = 1)
- Sample 5 (TCAGTCAGTCAG):

  - Does not match any patterns (all fields = 0)
- Sample 6 (ATATCGCGCTAG):

  - Does not start with ATG (has\_start = 0)
  - Ends with TAG (has\_stop = 1)
  - Starts with ATAT (has\_atat = 1)
  - Does not contain at least 3 consecutive 'G's (has\_ggg = 0)
- Sample 7 (CGTATGCGTCGTA):

  - Does not start with ATG (has\_start = 0)
  - Does not end with TAA, "TAG", or "TGA" (has\_stop = 0)
  - Does not contain ATAT (has\_atat = 0)
  - Does not contain at least 3 consecutive 'G's (has\_ggg = 0)

**Note:**

- The result is ordered by sample\_id in ascending order
- For each pattern, 1 indicates the pattern is present and 0 indicates it is not present

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

_No starter code available._

## C++ Starter Code

_No starter code available._
