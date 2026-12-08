---
id: "3159"
slug: "find-occurrences-of-an-element-in-an-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 79.55551399538682
likes: 27
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-occurrences-of-an-element-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/find-occurrences-of-an-element-in-an-array/"
---

# 3159. 查询数组中元素的出现位置 / Find Occurrences of an Element in an Array

## 中文题目

给你一个整数数组 `nums` ，一个整数数组 `queries` 和一个整数 `x` 。

对于每个查询 `queries[i]` ，你需要找到 `nums` 中第 `queries[i]` 个 `x` 的位置，并返回它的下标。如果数组中 `x` 的出现次数少于 `queries[i]` ，该查询的答案为 -1 。

请你返回一个整数数组 `answer` ，包含所有查询的答案。

**示例 1：**

**输入：**nums = \[1,3,1,7\], queries = \[1,3,2,4\], x = 1

**输出：**\[0,-1,2,-1\]

**解释：**

- 第 1 个查询，第一个 1 出现在下标 0 处。
- 第 2 个查询，`nums` 中只有两个 1 ，所以答案为 -1 。
- 第 3 个查询，第二个 1 出现在下标 2 处。
- 第 4 个查询，`nums` 中只有两个 1 ，所以答案为 -1 。

**示例 2：**

**输入：**nums = \[1,2,3\], queries = \[10\], x = 5

**输出：**\[-1\]

**解释：**

- 第 1 个查询，`nums` 中没有 5 ，所以答案为 -1 。

**提示：**

- `1 <= nums.length, queries.length <= 105`
- `1 <= queries[i] <= 105`
- `1 <= nums[i], x <= 104`

## English Statement

You are given an integer array `nums`, an integer array `queries`, and an integer `x`.

For each `queries[i]`, you need to find the index of the `queries[i]th` occurrence of `x` in the `nums` array. If there are fewer than `queries[i]` occurrences of `x`, the answer should be -1 for that query.

Return an integer array `answer` containing the answers to all queries.

**Example 1:**

**Input:** nums = \[1,3,1,7\], queries = \[1,3,2,4\], x = 1

**Output:** \[0,-1,2,-1\]

**Explanation:**

- For the 1<sup>st</sup> query, the first occurrence of 1 is at index 0.
- For the 2<sup>nd</sup> query, there are only two occurrences of 1 in `nums`, so the answer is -1.
- For the 3<sup>rd</sup> query, the second occurrence of 1 is at index 2.
- For the 4<sup>th</sup> query, there are only two occurrences of 1 in `nums`, so the answer is -1.

**Example 2:**

**Input:** nums = \[1,2,3\], queries = \[10\], x = 5

**Output:** \[-1\]

**Explanation:**

- For the 1<sup>st</sup> query, 5 doesn't exist in `nums`, so the answer is -1.

**Constraints:**

- `1 <= nums.length, queries.length <= 105`
- `1 <= queries[i] <= 105`
- `1 <= nums[i], x <= 104`

## Hints

- Compress the array `nums` and save all the occurrences of each element in the separate arrays.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def occurrencesOfElement(self, nums: List[int], queries: List[int], x: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> occurrencesOfElement(vector<int>& nums, vector<int>& queries, int x) {
        
    }
};
```
