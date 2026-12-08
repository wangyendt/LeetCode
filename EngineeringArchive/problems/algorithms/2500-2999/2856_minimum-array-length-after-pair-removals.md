---
id: "2856"
slug: "minimum-array-length-after-pair-removals"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","two-pointers","binary-search","counting"]
ac_rate: 42.038093396500045
likes: 46
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-array-length-after-pair-removals/"
leetcode_com_url: "https://leetcode.com/problems/minimum-array-length-after-pair-removals/"
---

# 2856. 删除数对后的最小数组长度 / Minimum Array Length After Pair Removals

## 中文题目

给你一个下标从 **0** 开始的 **非递减** 整数数组 `nums` 。

你可以执行以下操作任意次：

- 选择 **两个** 下标 `i` 和 `j` ，满足 `nums[i] < nums[j]` 。
- 将 `nums` 中下标在 `i` 和 `j` 处的元素删除。剩余元素按照原来的顺序组成新的数组，下标也重新从 **0** 开始编号。

请你返回一个整数，表示执行以上操作任意次后（可以执行 **0** 次），`nums` 数组的 **最小** 数组长度。

**示例 1：**

**输入：**nums = \[1,2,3,4\]

**输出：**0

**解释：**

![](https://pic.leetcode.cn/1716779983-AHhkVn-tcase1.gif)

**示例 2：**

**输入：**nums = \[1,1,2,2,3,3\]

**输出：**0

**解释：**

![](https://pic.leetcode.cn/1716779979-GyQhVf-tcase2.gif)

**示例 3：**

**输入：**nums = \[1000000000,1000000000\]

**输出：**2

**解释：**

由于两个数字相等，不能删除它们。

**示例 4：**

**输入：**nums = \[2,3,4,4,4\]

**输出：**1

**解释：**

![](https://pic.leetcode.cn/1716779940-qRRlHk-tcase3.gif)

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `nums` 是 **非递减** 数组。

## English Statement

Given an integer array `num` sorted in non-decreasing order.

You can perform the following operation any number of times:

- Choose **two** indices, `i` and `j`, where `nums[i] < nums[j]`.
- Then, remove the elements at indices `i` and `j` from `nums`. The remaining elements retain their original order, and the array is re-indexed.

Return the **minimum** length of `nums` after applying the operation zero or more times.

**Example 1:**

**Input:** nums = \[1,2,3,4\]

**Output:** 0

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/05/18/tcase1.gif)

**Example 2:**

**Input:** nums = \[1,1,2,2,3,3\]

**Output:** 0

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/05/19/tcase2.gif)

**Example 3:**

**Input:** nums = \[1000000000,1000000000\]

**Output:** 2

**Explanation:**

Since both numbers are equal, they cannot be removed.

**Example 4:**

**Input:** nums = \[2,3,4,4,4\]

**Output:** 1

**Explanation:**

![](https://assets.leetcode.com/uploads/2024/05/19/tcase3.gif)

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `nums` is sorted in **non-decreasing** order.

## Hints

- To minimize the length of the array, we should maximize the number of operations performed.
- To perform `k` operations, it is optimal to use the smallest `k` values and the largest `k` values in `nums`.
- What is the best way to make pairs from the smallest `k` values and the largest `k` values so it is possible to remove all the pairs?
- If we consider the smallest `k` values and the largest `k` values as two separate **sorted 0-indexed** arrays, `a` and `b`, It is optimal to pair `a[i]` and `b[i]`. So, a `k` is valid if `a[i] < b[i]` for all `i` in the range `[0, k - 1]`.
- The greatest possible valid `k` can be found using binary search.
- The answer is `nums.length - 2 * k`.

## Similar Questions

- [求出最多标记下标](https://leetcode.cn/problems/find-the-maximum-number-of-marked-indices/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minLengthAfterRemovals(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minLengthAfterRemovals(vector<int>& nums) {
        
    }
};
```
