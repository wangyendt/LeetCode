---
id: "3371"
slug: "identify-the-largest-outlier-in-an-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","counting","enumeration"]
ac_rate: 40.18988215162973
likes: 45
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/identify-the-largest-outlier-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/identify-the-largest-outlier-in-an-array/"
---

# 3371. 识别数组中的最大异常值 / Identify the Largest Outlier in an Array

## 中文题目

给你一个整数数组 `nums`。该数组包含 `n` 个元素，其中 **恰好** 有 `n - 2` 个元素是 **特殊数字** 。剩下的 **两个** 元素中，一个是所有 **特殊数字** 的 **和** ，另一个是 **异常值** 。

**异常值** 的定义是：既不是原始特殊数字之一，也不是表示元素和的那个数。

**注意**，特殊数字、和 以及 异常值 的下标必须 **不同** ，但可以共享 **相同** 的值。

返回 `nums` 中可能的 **最大****异常值**。

**示例 1：**

**输入：** nums = \[2,3,5,10\]

**输出：** 10

**解释：**

特殊数字可以是 2 和 3，因此和为 5，异常值为 10。

**示例 2：**

**输入：** nums = \[-2,-1,-3,-6,4\]

**输出：** 4

**解释：**

特殊数字可以是 -2、-1 和 -3，因此和为 -6，异常值为 4。

**示例 3：**

**输入：** nums = \[1,1,1,1,1,5,5\]

**输出：** 5

**解释：**

特殊数字可以是 1、1、1、1 和 1，因此和为 5，另一个 5 为异常值。

**提示：**

- `3 <= nums.length <= 105`
- `-1000 <= nums[i] <= 1000`
- 输入保证 `nums` 中至少存在 **一个** 可能的异常值。

## English Statement

You are given an integer array `nums`. This array contains `n` elements, where **exactly** `n - 2` elements are **special** **numbers**. One of the remaining **two** elements is the *sum* of these **special numbers**, and the other is an **outlier**.

An **outlier** is defined as a number that is *neither* one of the original special numbers *nor* the element representing the sum of those numbers.

**Note** that special numbers, the sum element, and the outlier must have **distinct** indices, but *may* share the **same** value.

Return the **largest** potential **outlier** in `nums`.

**Example 1:**

**Input:** nums = \[2,3,5,10\]

**Output:** 10

**Explanation:**

The special numbers could be 2 and 3, thus making their sum 5 and the outlier 10.

**Example 2:**

**Input:** nums = \[-2,-1,-3,-6,4\]

**Output:** 4

**Explanation:**

The special numbers could be -2, -1, and -3, thus making their sum -6 and the outlier 4.

**Example 3:**

**Input:** nums = \[1,1,1,1,1,5,5\]

**Output:** 5

**Explanation:**

The special numbers could be 1, 1, 1, 1, and 1, thus making their sum 5 and the other 5 as the outlier.

**Constraints:**

- `3 <= nums.length <= 105`
- `-1000 <= nums[i] <= 1000`
- The input is generated such that at least **one** potential outlier exists in `nums`.

## Hints

- What will be the value of array sum if we remove the outlier from it?
- Use hashmap to find occurrence of an element quickly.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def getLargestOutlier(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int getLargestOutlier(vector<int>& nums) {
        
    }
};
```
