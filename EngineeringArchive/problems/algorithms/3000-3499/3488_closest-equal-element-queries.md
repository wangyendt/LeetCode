---
id: "3488"
slug: "closest-equal-element-queries"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","binary-search"]
ac_rate: 47.67439068315524
likes: 63
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/closest-equal-element-queries/"
leetcode_com_url: "https://leetcode.com/problems/closest-equal-element-queries/"
---

# 3488. 距离最小相等元素查询 / Closest Equal Element Queries

## 中文题目

给你一个 **环形** 数组 `nums` 和一个数组 `queries` 。

对于每个查询 `i` ，你需要找到以下内容：

- 数组 `nums` 中下标 `queries[i]` 处的元素与 **任意** 其他下标 `j`（满足 `nums[j] == nums[queries[i]]`）之间的 **最小** 距离。如果不存在这样的下标 `j`，则该查询的结果为 `-1` 。

返回一个数组 `answer`，其大小与 `queries` 相同，其中 `answer[i]` 表示查询`i`的结果。

**示例 1：**

**输入：** nums = \[1,3,1,4,1,3,2\], queries = \[0,3,5\]

**输出：** \[2,-1,3\]

**解释：**

- 查询 0：下标 `queries[0] = 0` 处的元素为 `nums[0] = 1` 。最近的相同值下标为 2，距离为 2。
- 查询 1：下标 `queries[1] = 3` 处的元素为 `nums[3] = 4` 。不存在其他包含值 4 的下标，因此结果为 -1。
- 查询 2：下标 `queries[2] = 5` 处的元素为 `nums[5] = 3` 。最近的相同值下标为 1，距离为 3（沿着循环路径：`5 -> 6 -> 0 -> 1`）。

**示例 2：**

**输入：** nums = \[1,2,3,4\], queries = \[0,1,2,3\]

**输出：** \[-1,-1,-1,-1\]

**解释：**

数组 `nums` 中的每个值都是唯一的，因此没有下标与查询的元素值相同。所有查询的结果均为 -1。

**提示：**

- `1 <= queries.length <= nums.length <= 105`
- `1 <= nums[i] <= 106`
- `0 <= queries[i] < nums.length`

## English Statement

You are given a **circular** array `nums` and an array `queries`.

For each query `i`, you have to find the following:

- The **minimum** distance between the element at index `queries[i]` and **any** other index `j` in the **circular** array, where `nums[j] == nums[queries[i]]`. If no such index exists, the answer for that query should be -1.

Return an array `answer` of the **same** size as `queries`, where `answer[i]` represents the result for query `i`.

**Example 1:**

**Input:** nums = \[1,3,1,4,1,3,2\], queries = \[0,3,5\]

**Output:** \[2,-1,3\]

**Explanation:**

- Query 0: The element at `queries[0] = 0` is `nums[0] = 1`. The nearest index with the same value is 2, and the distance between them is 2.
- Query 1: The element at `queries[1] = 3` is `nums[3] = 4`. No other index contains 4, so the result is -1.
- Query 2: The element at `queries[2] = 5` is `nums[5] = 3`. The nearest index with the same value is 1, and the distance between them is 3 (following the circular path: `5 -> 6 -> 0 -> 1`).

**Example 2:**

**Input:** nums = \[1,2,3,4\], queries = \[0,1,2,3\]

**Output:** \[-1,-1,-1,-1\]

**Explanation:**

Each value in `nums` is unique, so no index shares the same value as the queried element. This results in -1 for all queries.

**Constraints:**

- `1 <= queries.length <= nums.length <= 105`
- `1 <= nums[i] <= 106`
- `0 <= queries[i] < nums.length`

## Hints

- Use a dictionary that maps each unique value in the array to a sorted list of its indices.
- For each query, use binary search on the sorted indices list to find the nearest occurrences of the target value.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def solveQueries(self, nums: List[int], queries: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> solveQueries(vector<int>& nums, vector<int>& queries) {
        
    }
};
```
