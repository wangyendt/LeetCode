---
id: "4074"
slug: "maximum-product-pair-with-target-sum"
difficulty: "Easy"
category: "Algorithms"
tags: []
ac_rate: 55.01587301587302
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-product-pair-with-target-sum/"
leetcode_com_url: "https://leetcode.com/problems/maximum-product-pair-with-target-sum/"
---

# 4074. 和为目标值的最大乘积对 / Maximum Product Pair With Target Sum

## 中文题目

给你一个整数数组 `nums` 和一个整数 `target`。

当一个由 **不同** 下标组成的二元组 `(i, j)` 满足以下条件，称它是 **有效的** ：

- `nums[i] + nums[j] == target`
- `nums[i] > nums[j]`

返回一个 **有效的** 二元组 `[i, j]`，使其 **乘积** `nums[i] * nums[j]` 在所有有效二元组中是 **最大** 的。如果不存在有效的二元组，返回 `[-1, -1]`。

如果有多个有效二元组都能达到 **最大** 乘积，你可以返回其中的 **任意一个** 。

**示例 1：**

**输入：** nums = \[1,2,3,4\], target = 5

**输出：** \[2,1\]

**解释：**

存在 2 个有效的二元组：

| 序号 | `(i, j)` | `nums[i]` | `nums[j]` | 和 | 积 |
| --- | --- | --- | --- | --- | --- |
| 1 | (3, 0) | 4 | 1 | 5 | 4 |
| 2 | (2, 1) | 3 | 2 | 5 | 6 |

两个二元组的和均为 5 且满足 `nums[i] > nums[j]`。第二个二元组的乘积更大，`3 * 2 = 6`，因此答案是 `[2, 1]`。

**示例 2：**

**输入：** nums = \[-3,-1,4,2\], target = 1

**输出：** \[3,1\]

**解释：**

存在 2 个有效的二元组：

| 序号 | `(i, j)` | `nums[i]` | `nums[j]` | 和 | 积 |
| --- | --- | --- | --- | --- | --- |
| 1 | (2, 0) | 4 | -3 | 1 | -12 |
| 2 | (3, 1) | 2 | -1 | 1 | -2 |

由于 `-2 > -12`，因此选择下标 `(3, 1)` 对应的二元组，答案是 `[3, 1]`。

**示例 3：**

**输入：** nums = \[3,3,5\], target = 6

**输出：** \[-1,-1\]

**解释：**

不存在有效的二元组，因为 `nums[0]` 和 `nums[1]` 的和虽然为 6，但它们是相等的。

**提示：**

- `2 <= nums.length <= 100`
- `-100 <= nums[i], target <= 100`

## English Statement

You are given an integer array `nums` and an integer `target`.

A pair of **distinct** indices `(i, j)` is **valid** if:

- `nums[i] + nums[j] == target`
- `nums[i] > nums[j]`

Return a **valid** pair `[i, j]` whose **product** `nums[i] * nums[j]` is **maximum** among all valid pairs. If no valid pair exists, return `[-1, -1]`.

If multiple valid pairs achieve the **maximum** product, you may return **any** of them.

**Example 1:**

**Input:** nums = \[1,2,3,4\], target = 5

**Output:** \[2,1\]

**Explanation:**

There are 2 valid pairs:

| No. | `(i, j)` | `nums[i]` | `nums[j]` | Sum | Product |
| --- | --- | --- | --- | --- | --- |
| 1 | (3, 0) | 4 | 1 | 5 | 4 |
| 2 | (2, 1) | 3 | 2 | 5 | 6 |

Both pairs sum to 5 and satisfy `nums[i] > nums[j]`. The second pair has the larger product, `3 * 2 = 6`, so the answer is `[2, 1]`.

**Example 2:**

**Input:** nums = \[-3,-1,4,2\], target = 1

**Output:** \[3,1\]

**Explanation:**

There are 2 valid pairs:

| No. | `(i, j)` | `nums[i]` | `nums[j]` | Sum | Product |
| --- | --- | --- | --- | --- | --- |
| 1 | (2, 0) | 4 | -3 | 1 | -12 |
| 2 | (3, 1) | 2 | -1 | 1 | -2 |

Since `-2 > -12`, the pair at indices `(3, 1)` is chosen and the answer is `[3, 1]`.

**Example 3:**

**Input:** nums = \[3,3,5\], target = 6

**Output:** \[-1,-1\]

**Explanation:**

**​​​​​​​**No valid pair exists, since `nums[0]` and `nums[1]` sum to 6 but are equal.

**Constraints:**

- `2 <= nums.length <= 100`
- `-100 <= nums[i], target <= 100`​​​​​​​

## Hints

- **1a (Enumeration)**: Enumerate every pair of indices and check whether their values sum to `target` and are different..
- **1b (Enumeration)**: Keep the valid pair with the largest product, even if that product is negative. Return the index of the larger value first.
- **2a (Hash Map)**: Store an index for each value. For a value `x`, its required partner is `target - x`.
- **2b (Hash Map)**: Ignore partners equal to `x`. Compare the products of the remaining matching pairs and return their indices in the required order.
- **3a (Sorting and Two Pointers)**: Sort the values together with their original indices, then use two pointers to find pairs summing to `target`.
- **3b (Sorting and Two Pointers)**: Among matching pairs with different values, keep the one with the largest product and return the original indices, with the larger value first

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxProductPair(self, nums: list[int], target: int) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> maxProductPair(vector<int>& nums, int target) {
        
    }
};
```
