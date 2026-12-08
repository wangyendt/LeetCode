---
id: "2357"
slug: "make-array-zero-by-subtracting-equal-amounts"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","array","hash-table","sorting","simulation","heap-priority-queue"]
ac_rate: 75.19132557547438
likes: 122
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/make-array-zero-by-subtracting-equal-amounts/"
leetcode_com_url: "https://leetcode.com/problems/make-array-zero-by-subtracting-equal-amounts/"
---

# 2357. 使数组中所有元素都等于零 / Make Array Zero by Subtracting Equal Amounts

## 中文题目

给你一个非负整数数组 `nums` 。在一步操作中，你必须：

- 选出一个正整数 `x` ，`x` 需要小于或等于 `nums` 中 **最小** 的 **非零** 元素。
- `nums` 中的每个正整数都减去 `x`。

返回使 `nums` 中所有元素都等于 `0` 需要的 **最少** 操作数。

**示例 1：**

```
输入：nums = [1,5,0,3,5]
输出：3
解释：
第一步操作：选出 x = 1 ，之后 nums = [0,4,0,2,4] 。
第二步操作：选出 x = 2 ，之后 nums = [0,2,0,0,2] 。
第三步操作：选出 x = 2 ，之后 nums = [0,0,0,0,0] 。
```

**示例 2：**

```
输入：nums = [0]
输出：0
解释：nums 中的每个元素都已经是 0 ，所以不需要执行任何操作。
```

**提示：**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 100`

## English Statement

You are given a non-negative integer array `nums`. In one operation, you must:

- Choose a positive integer `x` such that `x` is less than or equal to the **smallest non-zero** element in `nums`.
- Subtract `x` from every **positive** element in `nums`.

Return *the **minimum** number of operations to make every element in* `nums` *equal to* `0`.

**Example 1:**

```
Input: nums = [1,5,0,3,5]
Output: 3
Explanation:
In the first operation, choose x = 1. Now, nums = [0,4,0,2,4].
In the second operation, choose x = 2. Now, nums = [0,2,0,0,2].
In the third operation, choose x = 2. Now, nums = [0,0,0,0,0].
```

**Example 2:**

```
Input: nums = [0]
Output: 0
Explanation: Each element in nums is already 0 so no operations are needed.
```

**Constraints:**

- `1 <= nums.length <= 100`
- `0 <= nums[i] <= 100`

## Hints

- It is always best to set x as the smallest non-zero element in nums.
- Elements with the same value will always take the same number of operations to become 0. Contrarily, elements with different values will always take a different number of operations to become 0.
- The answer is the number of unique non-zero numbers in nums.

## Similar Questions

- [存在重复元素](https://leetcode.cn/problems/contains-duplicate/) (Easy)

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
