---
id: "3507"
slug: "minimum-pair-removal-to-sort-array-i"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","linked-list","doubly-linked-list","ordered-set","simulation","heap-priority-queue"]
ac_rate: 59.822598968801884
likes: 34
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-pair-removal-to-sort-array-i/"
leetcode_com_url: "https://leetcode.com/problems/minimum-pair-removal-to-sort-array-i/"
---

# 3507. 移除最小数对使数组有序 I / Minimum Pair Removal to Sort Array I

## 中文题目

给你一个数组 `nums`，你可以执行以下操作任意次数：

- 选择 **相邻** 元素对中 **和最小** 的一对。如果存在多个这样的对，选择最左边的一个。
- 用它们的和替换这对元素。

返回将数组变为 **非递减** 所需的 **最小操作次数** 。

如果一个数组中每个元素都大于或等于它前一个元素（如果存在的话），则称该数组为**非递减**。

**示例 1：**

**输入：** nums = \[5,2,3,1\]

**输出：** 2

**解释：**

- 元素对 `(3,1)` 的和最小，为 4。替换后 `nums = [5,2,4]`。
- 元素对 `(2,4)` 的和为 6。替换后 `nums = [5,6]`。

数组 `nums` 在两次操作后变为非递减。

**示例 2：**

**输入：** nums = \[1,2,2\]

**输出：** 0

**解释：**

数组 `nums` 已经是非递减的。

**提示：**

- `1 <= nums.length <= 50`
- `-1000 <= nums[i] <= 1000`

## English Statement

Given an array `nums`, you can perform the following operation any number of times:

- Select the **adjacent** pair with the **minimum** sum in `nums`. If multiple such pairs exist, choose the leftmost one.
- Replace the pair with their sum.

Return the **minimum number of operations** needed to make the array **non-decreasing**.

An array is said to be **non-decreasing** if each element is greater than or equal to its previous element (if it exists).

**Example 1:**

**Input:** nums = \[5,2,3,1\]

**Output:** 2

**Explanation:**

- The pair `(3,1)` has the minimum sum of 4. After replacement, `nums = [5,2,4]`.
- The pair `(2,4)` has the minimum sum of 6. After replacement, `nums = [5,6]`.

The array `nums` became non-decreasing in two operations.

**Example 2:**

**Input:** nums = \[1,2,2\]

**Output:** 0

**Explanation:**

The array `nums` is already sorted.

**Constraints:**

- `1 <= nums.length <= 50`
- `-1000 <= nums[i] <= 1000`

## Hints

- Simulate the operations

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumPairRemoval(vector<int>& nums) {
        
    }
};
```
