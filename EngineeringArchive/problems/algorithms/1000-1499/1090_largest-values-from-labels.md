---
id: "1090"
slug: "largest-values-from-labels"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","counting","sorting"]
ac_rate: 67.4399744415227
likes: 103
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/largest-values-from-labels/"
leetcode_com_url: "https://leetcode.com/problems/largest-values-from-labels/"
---

# 1090. 受标签影响的最大值 / Largest Values From Labels

## 中文题目

以两个整数数组 `values` 和 `labels` 给定 `n` 个项的值和标签，并且给出两个整数 `numWanted` 和 `useLimit` 。

你的任务是从这些项中找到一个值的和 **最大** 的子集使得：

- 项的数量 **最多** 为 `numWanted`。
- 相同标签的项的数量 **最多** 为 `useLimit`。

返回最大的和。

**示例 1：**

**输入：**values = \[5,4,3,2,1\], labels = \[1,1,2,2,3\], numWanted = 3, useLimit = 1

**输出：**9

**解释：**

选择的子集是第一个、第三个和第五个项，其值之和为 5 + 3 + 1。

**示例 2：**

**输入：**values = \[5,4,3,2,1\], labels = \[1,3,3,3,2\], numWanted = 3, useLimit = 2

**输出：**12

**解释：**

选择的子集是第一个、第二个和第三个项，其值之和为 5 + 4 + 3。

**示例 3：**

**输入：**values = \[9,8,8,7,6\], labels = \[0,0,0,1,1\], numWanted = 3, useLimit = 1

**输出：**16

**解释：**

选择的子集是第一个和第四个项，其值之和为 9 + 7。

**提示：**

- `n == values.length == labels.length`
- `1 <= n <= 2 * 104`
- `0 <= values[i], labels[i] <= 2 * 104`
- `1 <= numWanted, useLimit <= n`

## English Statement

You are given `n` item's value and label as two integer arrays `values` and `labels`. You are also given two integers `numWanted` and `useLimit`.

Your task is to find a subset of items with the **maximum sum** of their values such that:

- The number of items is **at most** `numWanted`.
- The number of items with the same label is **at most** `useLimit`.

Return the maximum sum.

**Example 1:**

**Input:** values = \[5,4,3,2,1\], labels = \[1,1,2,2,3\], numWanted = 3, useLimit = 1

**Output:** 9

**Explanation:**

The subset chosen is the first, third, and fifth items with the sum of values 5 + 3 + 1.

**Example 2:**

**Input:** values = \[5,4,3,2,1\], labels = \[1,3,3,3,2\], numWanted = 3, useLimit = 2

**Output:** 12

**Explanation:**

The subset chosen is the first, second, and third items with the sum of values 5 + 4 + 3.

**Example 3:**

**Input:** values = \[9,8,8,7,6\], labels = \[0,0,0,1,1\], numWanted = 3, useLimit = 1

**Output:** 16

**Explanation:**

The subset chosen is the first and fourth items with the sum of values 9 + 7.

**Constraints:**

- `n == values.length == labels.length`
- `1 <= n <= 2 * 104`
- `0 <= values[i], labels[i] <= 2 * 104`
- `1 <= numWanted, useLimit <= n`

## Hints

- Consider the items in order from largest to smallest value, and greedily take the items if they fall under the use\_limit. We can keep track of how many items of each label are used by using a hash table.

## Similar Questions

- [选择不同 X 值三元组使 Y 值之和最大](https://leetcode.cn/problems/maximize-ysum-by-picking-a-triplet-of-distinct-xvalues/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def largestValsFromLabels(self, values: list[int], labels: list[int], numWanted: int, useLimit: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int largestValsFromLabels(vector<int>& values, vector<int>& labels, int numWanted, int useLimit) {
        
    }
};
```
