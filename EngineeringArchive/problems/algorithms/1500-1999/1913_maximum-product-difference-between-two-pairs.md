---
id: "1913"
slug: "maximum-product-difference-between-two-pairs"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","sorting","quicksort"]
ac_rate: 79.92011427362183
likes: 52
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-product-difference-between-two-pairs/"
leetcode_com_url: "https://leetcode.com/problems/maximum-product-difference-between-two-pairs/"
---

# 1913. 两个数对之间的最大乘积差 / Maximum Product Difference Between Two Pairs

## 中文题目

两个数对 `(a, b)` 和 `(c, d)` 之间的 **乘积差** 定义为 `(a * b) - (c * d)` 。

- 例如，`(5, 6)` 和 `(2, 7)` 之间的乘积差是 `(5 * 6) - (2 * 7) = 16` 。

给你一个整数数组 `nums` ，选出四个 **不同的** 下标 `w`、`x`、`y` 和 `z` ，使数对 `(nums[w], nums[x])` 和 `(nums[y], nums[z])` 之间的 **乘积差** 取到 **最大值** 。

返回以这种方式取得的乘积差中的 **最大值** 。

**示例 1：**

```
输入：nums = [5,6,2,7,4]
输出：34
解释：可以选出下标为 1 和 3 的元素构成第一个数对 (6, 7) 以及下标 2 和 4 构成第二个数对 (2, 4)
乘积差是 (6 * 7) - (2 * 4) = 34
```

**示例 2：**

```
输入：nums = [4,2,5,9,7,4,8]
输出：64
解释：可以选出下标为 3 和 6 的元素构成第一个数对 (9, 8) 以及下标 1 和 5 构成第二个数对 (2, 4)
乘积差是 (9 * 8) - (2 * 4) = 64
```

**提示：**

- `4 <= nums.length <= 104`
- `1 <= nums[i] <= 104`

## English Statement

The **product difference** between two pairs `(a, b)` and `(c, d)` is defined as `(a * b) - (c * d)`.

- For example, the product difference between `(5, 6)` and `(2, 7)` is `(5 * 6) - (2 * 7) = 16`.

Given an integer array `nums`, choose four **distinct** indices `w`, `x`, `y`, and `z` such that the **product difference** between pairs `(nums[w], nums[x])` and `(nums[y], nums[z])` is **maximized**.

Return *the **maximum** such product difference*.

**Example 1:**

```
Input: nums = [5,6,2,7,4]
Output: 34
Explanation: We can choose indices 1 and 3 for the first pair (6, 7) and indices 2 and 4 for the second pair (2, 4).
The product difference is (6 * 7) - (2 * 4) = 34.
```

**Example 2:**

```
Input: nums = [4,2,5,9,7,4,8]
Output: 64
Explanation: We can choose indices 3 and 6 for the first pair (9, 8) and indices 1 and 5 for the second pair (2, 4).
The product difference is (9 * 8) - (2 * 4) = 64.
```

**Constraints:**

- `4 <= nums.length <= 104`
- `1 <= nums[i] <= 104`

## Hints

- If you only had to find the maximum product of 2 numbers in an array, which 2 numbers should you choose?
- We only need to worry about 4 numbers in the array.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxProductDifference(vector<int>& nums) {
        
    }
};
```
