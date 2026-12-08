---
id: "2826"
slug: "sorting-three-groups"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","dynamic-programming"]
ac_rate: 67.98714812515973
likes: 54
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sorting-three-groups/"
leetcode_com_url: "https://leetcode.com/problems/sorting-three-groups/"
---

# 2826. 将三个组排序 / Sorting Three Groups

## 中文题目

给你一个整数数组 `nums` 。`nums` 的每个元素是 1，2 或 3。在每次操作中，你可以删除 `nums` 中的一个元素。返回使 nums 成为 **非递减** 顺序所需操作数的 **最小值**。

**示例 1：**

```
输入：nums = [2,1,3,2,1]
输出：3
解释：
其中一个最优方案是删除 nums[0]，nums[2] 和 nums[3]。
```

**示例 2：**

```
输入：nums = [1,3,2,1,3,3]
输出：2
解释：
其中一个最优方案是删除 nums[1] 和 nums[2]。
```

**示例 3：**

```
输入：nums = [2,2,2,2,3,3]
输出：0
解释：
nums 已是非递减顺序的。
```

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 3`

**进阶：**你可以使用 `O(n)` 时间复杂度以内的算法解决吗？

## English Statement

You are given an integer array `nums`. Each element in `nums` is 1, 2 or 3. In each operation, you can remove an element from `nums`. Return the **minimum** number of operations to make `nums` **non-decreasing**.

**Example 1:**

**Input:** nums = \[2,1,3,2,1\]

**Output:** 3

**Explanation:**

One of the optimal solutions is to remove `nums[0]`, `nums[2]` and `nums[3]`.

**Example 2:**

**Input:** nums = \[1,3,2,1,3,3\]

**Output:** 2

**Explanation:**

One of the optimal solutions is to remove `nums[1]` and `nums[2]`.

**Example 3:**

**Input:** nums = \[2,2,2,2,3,3\]

**Output:** 0

**Explanation:**

`nums` is already non-decreasing.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 3`

**Follow-up:** Can you come up with an algorithm that runs in `O(n)` time complexity?

## Hints

- The problem asks to change the array nums to make it sorted (i.e., all the 1s are on the left of 2s, and all the 2s are on the left of 3s.).
- We can try all the possibilities to make nums indices range in \[0, i) to 0 and \[i, j) to 1 and \[j, n) to 2. Note the ranges are left-close and right-open; each might be empty. Namely, 0 <= i <= j <= n.
- Count the changes we need for each possibility by comparing the expected and original values at each index position.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumOperations(vector<int>& nums) {
        
    }
};
```
