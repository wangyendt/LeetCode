---
id: "3627"
slug: "maximum-median-sum-of-subsequences-of-size-3"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 68.61626248216834
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-median-sum-of-subsequences-of-size-3/"
leetcode_com_url: "https://leetcode.com/problems/maximum-median-sum-of-subsequences-of-size-3/"
---

# 3627. 中位数之和的最大值 / Maximum Median Sum of Subsequences of Size 3

## 中文题目

给你一个整数数组 `nums`，其长度可以被 3 整除。

你需要通过多次操作将数组清空。在每一步操作中，你可以从数组中选择任意三个元素，计算它们的 **中位数** ，并将这三个元素从数组中移除。

奇数长度数组的 **中位数** 定义为数组按非递减顺序排序后位于中间的元素。

返回通过所有操作得到的 **中位数之和的最大值** 。

**示例 1：**

**输入：** nums = \[2,1,3,2,1,3\]

**输出：** 5

**解释：**

- 第一步，选择下标为 2、4 和 5 的元素，它们的中位数是 3。移除这些元素后，`nums` 变为 `[2, 1, 2]`。
- 第二步，选择下标为 0、1 和 2 的元素，它们的中位数是 2。移除这些元素后，`nums` 变为空数组。

因此，中位数之和为 `3 + 2 = 5`。

**示例 2：**

**输入：** nums = \[1,1,10,10,10,10\]

**输出：** 20

**解释：**

- 第一步，选择下标为 0、2 和 3 的元素，它们的中位数是 10。移除这些元素后，`nums` 变为 `[1, 10, 10]`。
- 第二步，选择下标为 0、1 和 2 的元素，它们的中位数是 10。移除这些元素后，`nums` 变为空数组。

因此，中位数之和为 `10 + 10 = 20`。

**提示：**

- `1 <= nums.length <= 5 * 105`
- `nums.length % 3 == 0`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums` with a length divisible by 3.

You want to make the array empty in steps. In each step, you can select any three elements from the array, compute their **median**, and remove the selected elements from the array.

The **median** of an odd-length sequence is defined as the middle element of the sequence when it is sorted in non-decreasing order.

Return the **maximum** possible sum of the medians computed from the selected elements.

**Example 1:**

**Input:** nums = \[2,1,3,2,1,3\]

**Output:** 5

**Explanation:**

- In the first step, select elements at indices 2, 4, and 5, which have a median 3. After removing these elements, `nums` becomes `[2, 1, 2]`.
- In the second step, select elements at indices 0, 1, and 2, which have a median 2. After removing these elements, `nums` becomes empty.

Hence, the sum of the medians is `3 + 2 = 5`.

**Example 2:**

**Input:** nums = \[1,1,10,10,10,10\]

**Output:** 20

**Explanation:**

- In the first step, select elements at indices 0, 2, and 3, which have a median 10. After removing these elements, `nums` becomes `[1, 10, 10]`.
- In the second step, select elements at indices 0, 1, and 2, which have a median 10. After removing these elements, `nums` becomes empty.

Hence, the sum of the medians is `10 + 10 = 20`.

**Constraints:**

- `1 <= nums.length <= 5 * 105`
- `nums.length % 3 == 0`
- `1 <= nums[i] <= 109`

## Hints

- Sort the values in `nums`.
- Repeatedly pick the largest 2 values and the minimum value.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumMedianSum(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximumMedianSum(vector<int>& nums) {
        
    }
};
```
