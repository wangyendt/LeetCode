---
id: "3697"
slug: "compute-decimal-representation"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 61.98602307817325
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/compute-decimal-representation/"
leetcode_com_url: "https://leetcode.com/problems/compute-decimal-representation/"
---

# 3697. 计算十进制表示 / Compute Decimal Representation

## 中文题目

给你一个 **正整数** `n`。

如果一个正整数可以表示为 1 到 9 的单个数字和 10 的非负整数次幂的乘积，则称这个整数是一个 **10 进制分量**。例如，500、30 和 7 是 **10 进制分量** ，而 537、102 和 11 则不是。

请将 `n` 表示为若干 **仅由** 10 进制分量组成的和，且使用的 10 进制分量个数 **最少** 。

返回一个包含这些 **10 进制分量** 的数组，并按分量大小 **降序** 排列。

**示例 1：**

**输入：**n = 537

**输出：**\[500,30,7\]

**解释：**

我们可以将 537 表示为`500 + 30 + 7`。无法用少于 3 个 10 进制分量表示 537。

**示例 2：**

**输入：**n = 102

**输出：**\[100,2\]

**解释：**

我们可以将 102 表示为`100 + 2`。102 不是一个 10 进制分量，因此需要 2 个 10 进制分量。

**示例 3：**

**输入：**n = 6

**输出：**\[6\]

**解释：**

6 是一个 10 进制分量。

**提示：**

- `1 <= n <= 109`

## English Statement

You are given a **positive** integer `n`.

A positive integer is a **base-10 component** if it is the product of a single digit from 1 to 9 and a non-negative power of 10. For example, 500, 30, and 7 are **base-10 components**, while 537, 102, and 11 are not.

Express `n` as a sum of **only** base-10 components, using the **fewest** base-10 components possible.

Return an array containing these **base-10 components** in **descending** order.

**Example 1:**

**Input:** n = 537

**Output:** \[500,30,7\]

**Explanation:**

We can express 537 as `500 + 30 + 7`. It is impossible to express 537 as a sum using fewer than 3 base-10 components.

**Example 2:**

**Input:** n = 102

**Output:** \[100,2\]

**Explanation:**

We can express 102 as `100 + 2`. 102 is not a base-10 component, which means 2 base-10 components are needed.

**Example 3:**

**Input:** n = 6

**Output:** \[6\]

**Explanation:**

6 is a base-10 component.

**Constraints:**

- `1 <= n <= 109`

## Hints

- Break the number down digit by digit starting from the ones place.
- Each nonzero digit contributes a base-10 component.
- Collect all components and return them in descending order.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def decimalRepresentation(self, n: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> decimalRepresentation(int n) {
        
    }
};
```
