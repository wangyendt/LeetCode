---
id: "3505"
slug: "minimum-operations-to-make-elements-within-k-subarrays-equal"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","math","dynamic-programming","sliding-window","heap-priority-queue"]
ac_rate: 58.31301263577921
likes: 18
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-elements-within-k-subarrays-equal/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-elements-within-k-subarrays-equal/"
---

# 3505. 使 K 个子数组内元素相等的最少操作数 / Minimum Operations to Make Elements Within K Subarrays Equal

## 中文题目

给你一个整数数组 `nums` 和两个整数 `x` 和 `k`。你可以执行以下操作任意次（**包括零次**）：

- 将 `nums` 中的任意一个元素加 1 或减 1。

返回为了使 `nums` 中 **至少** 包含 `k` 个长度 **恰好** 为 `x` 的**不重叠子数组**（每个子数组中的所有元素都相等）所需要的 **最少** 操作数。

**子数组** 是数组中连续、非空的一段元素。

**示例 1：**

**输入：** nums = \[5,-2,1,3,7,3,6,4,-1\], x = 3, k = 2

**输出：** 8

**解释：**

- 进行 3 次操作，将 `nums[1]` 加 3；进行 2 次操作，将 `nums[3]` 减 2。得到的数组为 `[5, 1, 1, 1, 7, 3, 6, 4, -1]`。
- 进行 1 次操作，将 `nums[5]` 加 1；进行 2 次操作，将 `nums[6]` 减 2。得到的数组为 `[5, 1, 1, 1, 7, 4, 4, 4, -1]`。
- 现在，子数组 `[1, 1, 1]`（下标 1 到 3）和 `[4, 4, 4]`（下标 5 到 7）中的所有元素都相等。总共进行了 8 次操作，因此输出为 8。

**示例 2：**

**输入：** nums = \[9,-2,-2,-2,1,5\], x = 2, k = 2

**输出：** 3

**解释：**

- 进行 3 次操作，将 `nums[4]` 减 3。得到的数组为 `[9, -2, -2, -2, -2, 5]`。
- 现在，子数组 `[-2, -2]`（下标 1 到 2）和 `[-2, -2]`（下标 3 到 4）中的所有元素都相等。总共进行了 3 次操作，因此输出为 3。

**提示：**

- `2 <= nums.length <= 105`
- `-106 <= nums[i] <= 106`
- `2 <= x <= nums.length`
- `1 <= k <= 15`
- `2 <= k * x <= nums.length`

## English Statement

You are given an integer array `nums` and two integers, `x` and `k`. You can perform the following operation any number of times (**including zero**):

- Increase or decrease any element of `nums` by 1.

Return the **minimum** number of operations needed to have **at least** `k` *non-overlapping subarrays* of size **exactly** `x` in `nums`, where all elements within each subarray are equal.

**Example 1:**

**Input:** nums = \[5,-2,1,3,7,3,6,4,-1\], x = 3, k = 2

**Output:** 8

**Explanation:**

- Use 3 operations to add 3 to `nums[1]` and use 2 operations to subtract 2 from `nums[3]`. The resulting array is `[5, 1, 1, 1, 7, 3, 6, 4, -1]`.
- Use 1 operation to add 1 to `nums[5]` and use 2 operations to subtract 2 from `nums[6]`. The resulting array is `[5, 1, 1, 1, 7, 4, 4, 4, -1]`.
- Now, all elements within each subarray `[1, 1, 1]` (from indices 1 to 3) and `[4, 4, 4]` (from indices 5 to 7) are equal. Since 8 total operations were used, 8 is the output.

**Example 2:**

**Input:** nums = \[9,-2,-2,-2,1,5\], x = 2, k = 2

**Output:** 3

**Explanation:**

- Use 3 operations to subtract 3 from `nums[4]`. The resulting array is `[9, -2, -2, -2, -2, 5]`.
- Now, all elements within each subarray `[-2, -2]` (from indices 1 to 2) and `[-2, -2]` (from indices 3 to 4) are equal. Since 3 operations were used, 3 is the output.

**Constraints:**

- `2 <= nums.length <= 105`
- `-106 <= nums[i] <= 106`
- `2 <= x <= nums.length`
- `1 <= k <= 15`
- `2 <= k * x <= nums.length`

## Hints

- Making every element of an x-sized window equal to its median is optimal.
- Precalculate this for each window.

## Similar Questions

- [数据流的中位数](https://leetcode.cn/problems/find-median-from-data-stream/) (Hard)
- [最小操作次数使数组元素相等 II](https://leetcode.cn/problems/minimum-moves-to-equal-array-elements-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: List[int], x: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minOperations(vector<int>& nums, int x, int k) {
        
    }
};
```
