---
id: "3145"
slug: "find-products-of-elements-of-big-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","binary-search"]
ac_rate: 61.912161609552626
likes: 35
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-products-of-elements-of-big-array/"
leetcode_com_url: "https://leetcode.com/problems/find-products-of-elements-of-big-array/"
---

# 3145. 大数组元素的乘积 / Find Products of Elements of Big Array

## 中文题目

一个非负整数 `x` 的 **强数组** 指的是满足元素为 2 的幂且元素总和为 `x` 的最短有序数组。下表说明了如何确定 **强数组** 的示例。可以证明，`x` 对应的强数组是独一无二的。

| 数字 | 二进制表示 | 强数组 |
| --- | --- | --- |
| 1 | 00001 | \[1\] |
| 8 | 01000 | \[8\] |
| 10 | 01010 | \[2, 8\] |
| 13 | 01101 | \[1, 4, 8\] |
| 23 | 10111 | \[1, 2, 4, 16\] |

我们将每一个升序的正整数 `i` （即1，2，3等等）的 **强数组** 连接得到数组 `big_nums` ，`big_nums` 开始部分为 `[1, 2, 1, 2, 4, 1, 4, 2, 4, 1, 2, 4, 8, ...]` 。

给你一个二维整数数组 `queries` ，其中 `queries[i] = [fromi, toi, modi]` ，你需要计算 `(big_nums[fromi] * big_nums[fromi + 1] * ... * big_nums[toi]) % modi` 。

请你返回一个整数数组 `answer` ，其中 `answer[i]` 是第 `i` 个查询的答案。

**示例 1：**

**输入：**queries = \[\[1,3,7\]\]

**输出：**\[4\]

**解释：**

只有一个查询。

`big_nums[1..3] = [2,1,2]` 。它们的乘积为 4。结果为 `4 % 7 = 4`。

**示例 2：**

**输入：**queries = \[\[2,5,3\],\[7,7,4\]\]

**输出：**\[2,2\]

**解释：**

有两个查询。

第一个查询：`big_nums[2..5] = [1,2,4,1]` 。它们的乘积为 8 。结果为 `8 % 3 = 2`。

第二个查询：`big_nums[7] = 2` 。结果为 `2 % 4 = 2`。

**提示：**

- `1 <= queries.length <= 500`
- `queries[i].length == 3`
- `0 <= queries[i][0] <= queries[i][1] <= 1015`
- `1 <= queries[i][2] <= 105`

## English Statement

The **powerful array** of a non-negative integer `x` is defined as the shortest sorted array of powers of two that sum up to `x`. The table below illustrates examples of how the **powerful array** is determined. It can be proven that the powerful array of `x` is unique.

| num | Binary Representation | powerful array |
| --- | --- | --- |
| 1 | 00001 | \[1\] |
| 8 | 01000 | \[8\] |
| 10 | 01010 | \[2, 8\] |
| 13 | 01101 | \[1, 4, 8\] |
| 23 | 10111 | \[1, 2, 4, 16\] |

The array `big_nums` is created by concatenating the **powerful arrays** for every positive integer `i` in ascending order: 1, 2, 3, and so on. Thus, `big_nums` begins as `[1, 2, 1, 2, 4, 1, 4, 2, 4, 1, 2, 4, 8, ...]`.

You are given a 2D integer matrix `queries`, where for `queries[i] = [fromi, toi, modi]` you should calculate `(big_nums[fromi] * big_nums[fromi + 1] * ... * big_nums[toi]) % modi`.

Return an integer array `answer` such that `answer[i]` is the answer to the `ith` query.

**Example 1:**

**Input:** queries = \[\[1,3,7\]\]

**Output:** \[4\]

**Explanation:**

There is one query.

`big_nums[1..3] = [2,1,2]`. The product of them is 4. The result is `4 % 7 = 4.`

**Example 2:**

**Input:** queries = \[\[2,5,3\],\[7,7,4\]\]

**Output:** \[2,2\]

**Explanation:**

There are two queries.

First query: `big_nums[2..5] = [1,2,4,1]`. The product of them is 8. The result is `8 % 3 = 2`.

Second query: `big_nums[7] = 2`. The result is `2 % 4 = 2`.

**Constraints:**

- `1 <= queries.length <= 500`
- `queries[i].length == 3`
- `0 <= queries[i][0] <= queries[i][1] <= 1015`
- `1 <= queries[i][2] <= 105`

## Hints

- Find a way to calculate `f(n, i)` which is the total number of numbers in `[1, n]` when the `ith` bit is set in `O(log(n))` time.
- Use binary search to find the last number for each query (and there might be one “incomplete” number for the query).
- Use a similar way to find the product (we only need to save the sum of exponents of power of `2`).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findProductsOfElements(self, queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findProductsOfElements(vector<vector<long long>>& queries) {
        
    }
};
```
