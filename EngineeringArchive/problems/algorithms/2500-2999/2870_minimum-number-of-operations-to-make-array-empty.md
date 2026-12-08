---
id: "2870"
slug: "minimum-number-of-operations-to-make-array-empty"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","counting"]
ac_rate: 66.78269517652909
likes: 20
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-operations-to-make-array-empty/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-operations-to-make-array-empty/"
---

# 2870. 使数组为空的最少操作次数 / Minimum Number of Operations to Make Array Empty

## 中文题目

给你一个下标从 **0** 开始的正整数数组 `nums` 。

你可以对数组执行以下两种操作 **任意次** ：

- 从数组中选择 **两个** 值 **相等** 的元素，并将它们从数组中 **删除** 。
- 从数组中选择 **三个** 值 **相等** 的元素，并将它们从数组中 **删除** 。

请你返回使数组为空的 **最少** 操作次数，如果无法达成，请返回 `-1` 。

**示例 1：**

```
输入：nums = [2,3,3,2,2,4,2,3,4]
输出：4
解释：我们可以执行以下操作使数组为空：
- 对下标为 0 和 3 的元素执行第一种操作，得到 nums = [3,3,2,4,2,3,4] 。
- 对下标为 2 和 4 的元素执行第一种操作，得到 nums = [3,3,4,3,4] 。
- 对下标为 0 ，1 和 3 的元素执行第二种操作，得到 nums = [4,4] 。
- 对下标为 0 和 1 的元素执行第一种操作，得到 nums = [] 。
至少需要 4 步操作使数组为空。
```

**示例 2：**

```
输入：nums = [2,1,2,2,3,3]
输出：-1
解释：无法使数组为空。
```

**提示：**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

## English Statement

You are given a **0-indexed** array `nums` consisting of positive integers.

There are two types of operations that you can apply on the array **any** number of times:

- Choose **two** elements with **equal** values and **delete** them from the array.
- Choose **three** elements with **equal** values and **delete** them from the array.

Return *the **minimum** number of operations required to make the array empty, or* `-1` *if it is not possible*.

**Example 1:**

```
Input: nums = [2,3,3,2,2,4,2,3,4]
Output: 4
Explanation: We can apply the following operations to make the array empty:
- Apply the first operation on the elements at indices 0 and 3. The resulting array is nums = [3,3,2,4,2,3,4].
- Apply the first operation on the elements at indices 2 and 4. The resulting array is nums = [3,3,4,3,4].
- Apply the second operation on the elements at indices 0, 1, and 3. The resulting array is nums = [4,4].
- Apply the first operation on the elements at indices 0 and 1. The resulting array is nums = [].
It can be shown that we cannot make the array empty in less than 4 operations.
```

**Example 2:**

```
Input: nums = [2,1,2,2,3,3]
Output: -1
Explanation: It is impossible to empty the array.
```

**Constraints:**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 106`

**Note:** This question is the same as [2244: Minimum Rounds to Complete All Tasks.](https://leetcode.com/problems/minimum-rounds-to-complete-all-tasks/description/)

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOperations(vector<int>& nums) {
        
    }
};
```
