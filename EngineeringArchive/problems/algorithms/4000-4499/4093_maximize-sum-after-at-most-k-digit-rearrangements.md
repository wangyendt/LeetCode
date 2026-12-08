---
id: "4093"
slug: "maximize-sum-after-at-most-k-digit-rearrangements"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 63.971684053651266
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-sum-after-at-most-k-digit-rearrangements/"
leetcode_com_url: "https://leetcode.com/problems/maximize-sum-after-at-most-k-digit-rearrangements/"
---

# 4093. 至多 K 次数字重排后的最大和 / Maximize Sum After At Most K Digit Rearrangements

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个整数 `k`。

在一次操作中，你可以选择 `nums` 中的任意一个元素，并以任意顺序**重新排列**其十进制数字，组成一个新的整数。

返回在执行**至多** `k` 次操作后，数组元素之和的**最大值**。

**示例 1：**

**输入：** nums = \[123,45\], k = 1

**输出：** 366

**解释：**

- 选择 `nums[0] = 123`，重新排列其数字，得到 321。
- 数组变为 `[321, 45]`。因此，元素之和为 `321 + 45 = 366`。

**示例 2：**

**输入：** nums = \[102,90,14\], k = 2

**输出：** 341

**解释：**

- 选择 `nums[0] = 102`，重新排列其数字，得到 210。
- 选择 `nums[2] = 14`，重新排列其数字，得到 41。
- 数组变为 `[210, 90, 41]`。因此，元素之和为 `210 + 90 + 41 = 341`。

**提示：**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= n`

## English Statement

You are given an integer array `nums` of length `n` and an integer `k`.

In one operation, you may choose any element of `nums` and **rearrange** its decimal digits in any order to form a new integer.

Return the **maximum** possible sum of the array after performing **at most** `k` operations.

**Example 1:**

**Input:** nums = \[123,45\], k = 1

**Output:** 366

**Explanation:**

- We choose `nums[0] = 123` and rearrange its digits to form 321.
- The array becomes `[321, 45]`. Thus, the total sum is `321 + 45 = 366`.

**Example 2:**

**Input:** nums = \[102,90,14\], k = 2

**Output:** 341

**Explanation:**

- We choose `nums[0] = 102` and rearrange its digits to form 210.
- We choose `nums[2] = 14` and rearrange its digits to form 41.
- The array becomes `[210, 90, 41]`. Thus, the total sum is `210 + 90 + 41 = 341`.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`
- `1 <= k <= n`

## Hints

- **1a (Sorting Gains)**: The largest integer obtainable from an element has its digits arranged in decreasing order. Applying another operation to that element cannot improve it further.
- **1b (Sorting Gains)**: Compute each element's improvement, sort these gains in decreasing order, and add the largest `k` gains to the original sum.
- **2a (Min-Heap)**: Compute the improvement obtainable by arranging each element's digits in decreasing order.
- **2b (Min-Heap)**: Maintain a min-heap containing at most `k` positive gains, removing the smallest whenever its size exceeds `k`. Add the retained gains to the original sum.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maximizeSum(vector<int>& nums, int k) {
        
    }
};
```
