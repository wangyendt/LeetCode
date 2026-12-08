---
id: "3774"
slug: "absolute-difference-between-maximum-and-minimum-k-elements"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","sorting"]
ac_rate: 81.4829987709955
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/absolute-difference-between-maximum-and-minimum-k-elements/"
leetcode_com_url: "https://leetcode.com/problems/absolute-difference-between-maximum-and-minimum-k-elements/"
---

# 3774. 最大和最小 K 个元素的绝对差 / Absolute Difference Between Maximum and Minimum K Elements

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。

请计算以下两者的绝对差值：

- 数组中 `k` 个 **最大** 元素的**总和**；
- 数组中 `k` 个 **最小** 元素的**总和**。

返回表示此差值的整数。

**示例 1：**

**输入：** nums = \[5,2,2,4\], k = 2

**输出：** 5

**解释：**

- `k = 2` 个最大的元素是 4 和 5。它们的总和是 `4 + 5 = 9`。
- `k = 2` 个最小的元素是 2 和 2。它们的总和是 `2 + 2 = 4`。
- 绝对差值是 `abs(9 - 4) = 5`。

**示例 2：**

**输入：** nums = \[100\], k = 1

**输出：** 0

**解释：**

- 最大的元素是 100。
- 最小的元素是 100。
- 绝对差值是 `abs(100 - 100) = 0`。

**提示：**

- `1 <= n == nums.length <= 100`
- `1 <= nums[i] <= 100`
- `1 <= k <= n`

## English Statement

You are given an integer array `nums` and an integer `k`.

Find the absolute difference between:

- the **sum** of the `k` **largest** elements in the array; and
- the **sum** of the `k` **smallest** elements in the array.

Return an integer denoting this difference.

**Example 1:**

**Input:** nums = \[5,2,2,4\], k = 2

**Output:** 5

**Explanation:**

- The `k = 2` largest elements are 4 and 5. Their sum is `4 + 5 = 9`.
- The `k = 2` smallest elements are 2 and 2. Their sum is `2 + 2 = 4`.
- The absolute difference is `abs(9 - 4) = 5`.

**Example 2:**

**Input:** nums = \[100\], k = 1

**Output:** 0

**Explanation:**

- The largest element is 100.
- The smallest element is 100.
- The absolute difference is `abs(100 - 100) = 0`.

**Constraints:**

- `1 <= n == nums.length <= 100`
- `1 <= nums[i] <= 100`
- `1 <= k <= n`

## Hints

- Sort the array and find the difference between the first and last `k` values.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def absDifference(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int absDifference(vector<int>& nums, int k) {
        
    }
};
```
