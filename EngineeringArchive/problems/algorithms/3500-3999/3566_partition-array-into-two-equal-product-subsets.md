---
id: "3566"
slug: "partition-array-into-two-equal-product-subsets"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","recursion","array","enumeration"]
ac_rate: 46.44812786739677
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/partition-array-into-two-equal-product-subsets/"
leetcode_com_url: "https://leetcode.com/problems/partition-array-into-two-equal-product-subsets/"
---

# 3566. 等积子集的划分方案 / Partition Array into Two Equal Product Subsets

## 中文题目

给你一个整数数组 `nums`，其中包含的正整数 **互不相同** ，另给你一个整数 `target`。

请判断是否可以将 `nums` 分成两个 **非空**、**互不相交** 的 **子集** ，并且每个元素必须 **恰好** 属于 **一个** 子集，使得这两个子集中元素的乘积都等于 `target`。

如果存在这样的划分，返回 `true`；否则，返回 `false`。

**子集** 是数组中元素的一个选择集合。

**示例 1：**

**输入：** nums = \[3,1,6,8,4\], target = 24

**输出：** true

**解释：**子集 `[3, 8]` 和 `[1, 6, 4]` 的乘积均为 24。因此，输出为 true 。

**示例 2：**

**输入：** nums = \[2,5,3,7\], target = 15

**输出：** false

**解释：**无法将 `nums` 划分为两个非空的互不相交子集，使得它们的乘积均为 15。因此，输出为 false。

**提示：**

- `3 <= nums.length <= 12`
- `1 <= target <= 1015`
- `1 <= nums[i] <= 100`
- `nums` 中的所有元素互不相同。

## English Statement

You are given an integer array `nums` containing **distinct** positive integers and an integer `target`.

Determine if you can partition `nums` into two **non-empty** **disjoint** **subsets**, with each element belonging to **exactly one** subset, such that the product of the elements in each subset is equal to `target`.

Return `true` if such a partition exists and `false` otherwise.

A **subset** of an array is a selection of elements of the array.

**Example 1:**

**Input:** nums = \[3,1,6,8,4\], target = 24

**Output:** true

**Explanation:** The subsets `[3, 8]` and `[1, 6, 4]` each have a product of 24. Hence, the output is true.

**Example 2:**

**Input:** nums = \[2,5,3,7\], target = 15

**Output:** false

**Explanation:** There is no way to partition `nums` into two non-empty disjoint subsets such that both subsets have a product of 15. Hence, the output is false.

**Constraints:**

- `3 <= nums.length <= 12`
- `1 <= target <= 1015`
- `1 <= nums[i] <= 100`
- All elements of `nums` are **distinct**.

## Hints

- Try iterating over all subsets
- Use bitmasks

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def checkEqualPartitions(self, nums: List[int], target: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool checkEqualPartitions(vector<int>& nums, long long target) {
        
    }
};
```
