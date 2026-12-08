---
id: "3827"
slug: "count-monobit-integers"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","enumeration"]
ac_rate: 75.50369618785331
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-monobit-integers/"
leetcode_com_url: "https://leetcode.com/problems/count-monobit-integers/"
---

# 3827. 统计单比特整数 / Count Monobit Integers

## 中文题目

给你一个整数 `n`。

如果一个整数的二进制表示中所有位都相同，则称其为 **单比特数**（**Monobit**）。

返回范围`[0, n]`（包括两端）内 **单比特数** 的个数。

**示例 1：**

**输入：** n = 1

**输出：** 2

**解释：**

- 范围`[0, 1]`内的整数对应的二进制表示为`"0"`和`"1"`。
- 每个表示都由相同的位组成，因此答案是2。

**示例 2：**

**输入：** n = 4

**输出：** 3

**解释：**

- 范围`[0, 4]`内的整数对应的二进制表示为`"0"`、`"1"`、`"10"`、`"11"`和`"100"`。
- 只有`0`、`1`和`3`满足单比特条件。因此答案是3。

**提示：**

- `0 <= n <= 1000`

## English Statement

You are given an integer `n`.

An integer is called **Monobit** if all bits in its binary representation are the same.

Return the count of **Monobit** integers in the range `[0, n]` (inclusive).

**Example 1:**

**Input:** n = 1

**Output:** 2

**Explanation:**

- The integers in the range `[0, 1]` have binary representations `"0"` and `"1"`.
- Each representation consists of identical bits. Thus, the answer is 2.

**Example 2:**

**Input:** n = 4

**Output:** 3

**Explanation:**

- The integers in the range `[0, 4]` include binaries `"0"`, `"1"`, `"10"`, `"11"`, and `"100"`.
- Only 0, 1 and 3 satisfy the Monobit condition. Thus, the answer is 3.

**Constraints:**

- `0 <= n <= 1000`

## Hints

- Go through all the integers in the range `[0, n]` and count the monobit integers

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countMonobit(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countMonobit(int n) {
        
    }
};
```
