---
id: "3833"
slug: "count-dominant-indices"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","enumeration"]
ac_rate: 76.99136276391555
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-dominant-indices/"
leetcode_com_url: "https://leetcode.com/problems/count-dominant-indices/"
---

# 3833. 统计主导元素下标数 / Count Dominant Indices

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

当下标 `i` 满足以下条件时，该下标处的元素被称为 **主导元素**：`nums[i] > average(nums[i + 1], nums[i + 2], ..., nums[n - 1])`

你的任务是统计数组中 **主导元素** 的下标数。

**平均值** 是指一组数的总和除以该组数的个数得到的值。

**注意**：数组的 **最右边元素** 不算作 **主导元素** 。

**示例 1：**

**输入：** nums = \[5,4,3\]

**输出：** 2

**解释：**

- 在下标 `i = 0` 处，值 5 是主导元素，因为 `5 > average(4, 3) = 3.5`。
- 在下标 `i = 1` 处，值 4 是主导元素，相对于子数组 `[3]`。
- 下标 `i = 2` 不是主导元素，因为它右侧没有元素。因此答案是 2。

**示例 2：**

**输入：** nums = \[4,1,2\]

**输出：** 1

**解释：**

- 在下标 `i = 0` 处，值 4 是主导元素，相对于子数组 `[1, 2]`。
- 在下标 `i = 1` 处，值 1 不是主导元素。
- 下标 `i = 2` 不是主导元素，因为它右侧没有元素。因此答案是 1。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`​​​​​​​

## English Statement

You are given an integer array `nums` of length `n`.

An element at index `i` is called **dominant** if: `nums[i] > average(nums[i + 1], nums[i + 2], ..., nums[n - 1])`

Your task is to count the number of indices `i` that are **dominant**.

The **average** of a set of numbers is the value obtained by adding all the numbers together and dividing the sum by the total number of numbers.

**Note**: The **rightmost** element of any array is **not** **dominant**.

**Example 1:**

**Input:** nums = \[5,4,3\]

**Output:** 2

**Explanation:**

- At index `i = 0`, the value 5 is dominant as `5 > average(4, 3) = 3.5`.
- At index `i = 1`, the value 4 is dominant over the subarray `[3]`.
- Index `i = 2` is not dominant as there are no elements to its right. Thus, the answer is 2.

**Example 2:**

**Input:** nums = \[4,1,2\]

**Output:** 1

**Explanation:**

- At index `i = 0`, the value 4 is dominant over the subarray `[1, 2]`.
- At index `i = 1`, the value 1 is not dominant.
- Index `i = 2` is not dominant as there are no elements to its right. Thus, the answer is 1.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`​​​​​​​

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def dominantIndices(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int dominantIndices(vector<int>& nums) {
        
    }
};
```
