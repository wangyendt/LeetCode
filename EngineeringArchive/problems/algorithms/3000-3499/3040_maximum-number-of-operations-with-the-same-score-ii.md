---
id: "3040"
slug: "maximum-number-of-operations-with-the-same-score-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["memoization","array","dynamic-programming"]
ac_rate: 45.54919883387036
likes: 64
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-number-of-operations-with-the-same-score-ii/"
leetcode_com_url: "https://leetcode.com/problems/maximum-number-of-operations-with-the-same-score-ii/"
---

# 3040. 相同分数的最大操作数目 II / Maximum Number of Operations With the Same Score II

## 中文题目

给你一个整数数组 `nums` ，如果 `nums` **至少** 包含 `2` 个元素，你可以执行以下操作中的 **任意** 一个：

- 选择 `nums` 中最前面两个元素并且删除它们。
- 选择 `nums` 中最后两个元素并且删除它们。
- 选择 `nums` 中第一个和最后一个元素并且删除它们。

一次操作的 **分数** 是被删除元素的和。

在确保 **所有操作分数相同** 的前提下，请你求出 **最多** 能进行多少次操作。

请你返回按照上述要求 **最多** 可以进行的操作次数。

**示例 1：**

```
输入：nums = [3,2,1,2,3,4]
输出：3
解释：我们执行以下操作：
- 删除前两个元素，分数为 3 + 2 = 5 ，nums = [1,2,3,4] 。
- 删除第一个元素和最后一个元素，分数为 1 + 4 = 5 ，nums = [2,3] 。
- 删除第一个元素和最后一个元素，分数为 2 + 3 = 5 ，nums = [] 。
由于 nums 为空，我们无法继续进行任何操作。
```

**示例 2：**

```
输入：nums = [3,2,6,1,4]
输出：2
解释：我们执行以下操作：
- 删除前两个元素，分数为 3 + 2 = 5 ，nums = [6,1,4] 。
- 删除最后两个元素，分数为 1 + 4 = 5 ，nums = [6] 。
至多进行 2 次操作。
```

**提示：**

- `2 <= nums.length <= 2000`
- `1 <= nums[i] <= 1000`

## English Statement

Given an array of integers called `nums`, you can perform **any** of the following operation while `nums` contains **at least** `2` elements:

- Choose the first two elements of `nums` and delete them.
- Choose the last two elements of `nums` and delete them.
- Choose the first and the last elements of `nums` and delete them.

The **score** of the operation is the sum of the deleted elements.

Your task is to find the **maximum** number of operations that can be performed, such that **all operations have the same score**.

Return *the **maximum** number of operations possible that satisfy the condition mentioned above*.

**Example 1:**

```
Input: nums = [3,2,1,2,3,4]
Output: 3
Explanation: We perform the following operations:
- Delete the first two elements, with score 3 + 2 = 5, nums = [1,2,3,4].
- Delete the first and the last elements, with score 1 + 4 = 5, nums = [2,3].
- Delete the first and the last elements, with score 2 + 3 = 5, nums = [].
We are unable to perform any more operations as nums is empty.
```

**Example 2:**

```
Input: nums = [3,2,6,1,4]
Output: 2
Explanation: We perform the following operations:
- Delete the first two elements, with score 3 + 2 = 5, nums = [6,1,4].
- Delete the last two elements, with score 1 + 4 = 5, nums = [6].
It can be proven that we can perform at most 2 operations.
```

**Constraints:**

- `2 <= nums.length <= 2000`
- `1 <= nums[i] <= 1000`

## Hints

- After the first operation, the score of other operations is fixed.
- For the fixed score use dynamic programming `dp[l][r]` to find a maximum number of operations on the subarray `nums[l..r]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxOperations(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxOperations(vector<int>& nums) {
        
    }
};
```
