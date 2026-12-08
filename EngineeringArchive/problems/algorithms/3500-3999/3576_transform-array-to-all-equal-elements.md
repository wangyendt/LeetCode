---
id: "3576"
slug: "transform-array-to-all-equal-elements"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array"]
ac_rate: 45.422116527942926
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/transform-array-to-all-equal-elements/"
leetcode_com_url: "https://leetcode.com/problems/transform-array-to-all-equal-elements/"
---

# 3576. 数组元素相等转换 / Transform Array to All Equal Elements

## 中文题目

给你一个大小为 `n` 的整数数组 `nums`，其中只包含 `1` 和 `-1`，以及一个整数 `k`。

你可以最多进行 `k` 次以下操作：

- 选择一个下标 `i`（`0 <= i < n - 1`），然后将 `nums[i]` 和 `nums[i + 1]` 同时 **乘以** `-1`。

**注意：**你可以在 **不同** 的操作中多次选择相同的下标 `i`。

如果在最多 `k` 次操作后可以使数组的所有元素相等，则返回 `true`；否则，返回 `false`。

**示例 1：**

**输入：** nums = \[1,-1,1,-1,1\], k = 3

**输出：** true

**解释：**

我们可以通过以下两次操作使数组的所有元素相等：

- 选择下标 `i = 1`，将 `nums[1]` 和 `nums[2]` 同时乘以 -1。此时 `nums = [1,1,-1,-1,1]`。
- 选择下标 `i = 2`，将 `nums[2]` 和 `nums[3]` 同时乘以 -1。此时 `nums = [1,1,1,1,1]`。

**示例 2：**

**输入：** nums = \[-1,-1,-1,1,1,1\], k = 5

**输出：** false

**解释：**

在最多 5 次操作内，无法使数组的所有元素相等。

**提示：**

- `1 <= n == nums.length <= 105`
- `nums[i]` 的值为 `-1` 或 `1`。
- `1 <= k <= n`

## English Statement

You are given an integer array `nums` of size `n` containing only `1` and `-1`, and an integer `k`.

You can perform the following operation at most `k` times:

- Choose an index `i` (`0 <= i < n - 1`), and **multiply** both `nums[i]` and `nums[i + 1]` by `-1`.

**Note** that you can choose the same index `i` more than once in **different** operations.

Return `true` if it is possible to make all elements of the array **equal** after at most `k` operations, and `false` otherwise.

**Example 1:**

**Input:** nums = \[1,-1,1,-1,1\], k = 3

**Output:** true

**Explanation:**

We can make all elements in the array equal in 2 operations as follows:

- Choose index `i = 1`, and multiply both `nums[1]` and `nums[2]` by -1. Now `nums = [1,1,-1,-1,1]`.
- Choose index `i = 2`, and multiply both `nums[2]` and `nums[3]` by -1. Now `nums = [1,1,1,1,1]`.

**Example 2:**

**Input:** nums = \[-1,-1,-1,1,1,1\], k = 5

**Output:** false

**Explanation:**

It is not possible to make all array elements equal in at most 5 operations.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `nums[i]` is either -1 or 1.
- `1 <= k <= n`

## Hints

- Try converting all elements to 1 and separately to -1. For each case, calculate the minimum number of operations needed.
- Use a greedy approach: scan the array from left to right and apply an operation only when needed to fix mismatches.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def canMakeEqual(self, nums: List[int], k: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canMakeEqual(vector<int>& nums, int k) {
        
    }
};
```
