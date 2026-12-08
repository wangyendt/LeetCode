---
id: "3487"
slug: "maximum-unique-subarray-sum-after-deletion"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","array","hash-table"]
ac_rate: 49.00675358088217
likes: 28
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-unique-subarray-sum-after-deletion/"
leetcode_com_url: "https://leetcode.com/problems/maximum-unique-subarray-sum-after-deletion/"
---

# 3487. 删除后的最大子数组元素和 / Maximum Unique Subarray Sum After Deletion

## 中文题目

给你一个整数数组 `nums` 。

你可以从数组 `nums` 中删除任意数量的元素，但不能将其变为 **空** 数组。执行删除操作后，选出 `nums` 中满足下述条件的一个子数组：

1. 子数组中的所有元素 **互不相同** 。
2. **最大化** 子数组的元素和。

返回子数组的 **最大元素和** 。

**子数组** 是数组的一个连续、**非空** 的元素序列。

**示例 1：**

**输入：**nums = \[1,2,3,4,5\]

**输出：**15

**解释：**

不删除任何元素，选中整个数组得到最大元素和。

**示例 2：**

**输入：**nums = \[1,1,0,1,1\]

**输出：**1

**解释：**

删除元素 `nums[0] == 1`、`nums[1] == 1`、`nums[2] == 0` 和 `nums[3] == 1` 。选中整个数组 `[1]` 得到最大元素和。

**示例 3：**

**输入：**nums = \[1,2,-1,-2,1,0,-1\]

**输出：**3

**解释：**

删除元素 `nums[2] == -1` 和 `nums[3] == -2` ，从 `[1, 2, 1, 0, -1]` 中选中子数组 `[2, 1]` 以获得最大元素和。

**提示：**

- `1 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums`.

You are allowed to delete any number of elements from `nums` without making it **empty**. After performing the deletions, select a subarray of `nums` such that:

1. All elements in the subarray are **unique**.
2. The sum of the elements in the subarray is **maximized**.

Return the **maximum sum** of such a subarray.

**Example 1:**

**Input:** nums = \[1,2,3,4,5\]

**Output:** 15

**Explanation:**

Select the entire array without deleting any element to obtain the maximum sum.

**Example 2:**

**Input:** nums = \[1,1,0,1,1\]

**Output:** 1

**Explanation:**

Delete the element `nums[0] == 1`, `nums[1] == 1`, `nums[2] == 0`, and `nums[3] == 1`. Select the entire array `[1]` to obtain the maximum sum.

**Example 3:**

**Input:** nums = \[1,2,-1,-2,1,0,-1\]

**Output:** 3

**Explanation:**

Delete the elements `nums[2] == -1` and `nums[3] == -2`, and select the subarray `[2, 1]` from `[1, 2, 1, 0, -1]` to obtain the maximum sum.

**Constraints:**

- `1 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`

## Hints

- If the maximum element in the array is less than zero, the answer is the maximum element.
- Otherwise, the answer is the sum of all unique values that are greater than or equal to zero.

## Similar Questions

- [删除一次得到子数组最大和](https://leetcode.cn/problems/maximum-subarray-sum-with-one-deletion/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxSum(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxSum(vector<int>& nums) {
        
    }
};
```
