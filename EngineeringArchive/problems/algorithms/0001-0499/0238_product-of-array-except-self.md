---
id: "238"
slug: "product-of-array-except-self"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","prefix-sum"]
ac_rate: 77.5595258152998
likes: 2346
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/product-of-array-except-self/"
leetcode_com_url: "https://leetcode.com/problems/product-of-array-except-self/"
---

# 238. 除了自身以外数组的乘积 / Product of Array Except Self

## 中文题目

给你一个整数数组 `nums`，返回 数组 `answer` ，其中 `answer[i]` 等于 `nums` 中除了 `nums[i]` 之外其余各元素的乘积 。

题目数据 **保证** 数组 `nums`之中任意元素的全部前缀元素和后缀的乘积都在 **32 位** 整数范围内。

请 **不要使用除法，**且在 `O(n)` 时间复杂度内完成此题。

**示例 1:**

```
输入: nums = [1,2,3,4]
输出: [24,12,8,6]
```

**示例 2:**

```
输入: nums = [-1,1,0,-3,3]
输出: [0,0,9,0,0]
```

**提示：**

- `2 <= nums.length <= 105`
- `-30 <= nums[i] <= 30`
- 输入 **保证** 数组 `answer[i]` 在 **32 位** 整数范围内

**进阶：**你可以在 `O(1)` 的额外空间复杂度内完成这个题目吗？（ 出于对空间复杂度分析的目的，输出数组 **不被视为** 额外空间。）

## English Statement

Given an integer array `nums`, return *an array* `answer` *such that* `answer[i]` *is equal to the product of all the elements of* `nums` *except* `nums[i]`.

The product of any prefix or suffix of `nums` is **guaranteed** to fit in a **32-bit** integer.

You must write an algorithm that runs in `O(n)` time and without using the division operation.

**Example 1:**

```
Input: nums = [1,2,3,4]
Output: [24,12,8,6]
```

**Example 2:**

```
Input: nums = [-1,1,0,-3,3]
Output: [0,0,9,0,0]
```

**Constraints:**

- `2 <= nums.length <= 105`
- `-30 <= nums[i] <= 30`
- The input is generated such that `answer[i]` is **guaranteed** to fit in a **32-bit** integer.

**Follow up:** Can you solve the problem in `O(1)` extra space complexity? (The output array **does not** count as extra space for space complexity analysis.)

## Hints

- Think how you can efficiently utilize prefix and suffix products to calculate the product of all elements except self for each index. Can you pre-compute the prefix and suffix products in linear time to avoid redundant calculations?
- Can you minimize additional space usage by reusing memory or modifying the input array to store intermediate results?

## Similar Questions

- [接雨水](https://leetcode.cn/problems/trapping-rain-water/) (Hard)
- [乘积最大子数组](https://leetcode.cn/problems/maximum-product-subarray/) (Medium)
- [粉刷房子 II](https://leetcode.cn/problems/paint-house-ii/) (Hard)
- [删除元素后和的最小差值](https://leetcode.cn/problems/minimum-difference-in-sums-after-removal-of-elements/) (Hard)
- [构造乘积矩阵](https://leetcode.cn/problems/construct-product-matrix/) (Medium)
- [魔法序列的数组乘积之和](https://leetcode.cn/problems/find-sum-of-array-product-of-magical-sequences/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        
    }
};
```
