---
id: "4058"
slug: "maximum-pulse-value-after-one-subarray-rotation"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","prefix-sum"]
ac_rate: 50.29655990510083
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-pulse-value-after-one-subarray-rotation/"
leetcode_com_url: "https://leetcode.com/problems/maximum-pulse-value-after-one-subarray-rotation/"
---

# 4058. 一个子数组循环移动后的最大脉冲值 / Maximum Pulse Value After One Subarray Rotation

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

定义整数数组 `arr` 的 **脉冲值** 为从下标 0 开始的 **交替和** ：`pulse(arr) = arr[0] - arr[1] + arr[2] - arr[3] + ...`

你可以对 `nums` 执行 **至多一次** 操作：

- 选择两个下标 `l` 和 `r`，满足 `0 <= l < r <= n - 1`。
- 将子数组 `nums[l..r]` **循环左移****恰好** 一个位置。例如，`[a, b, c, d]` 变为 `[b, c, d, a]`。

返回执行 **至多一次** 该操作后可以获得的 **最大脉冲值**。

**子数组** 是数组中连续且 **非空** 的元素序列。

**示例 1：**

**输入：**nums = \[1,5,2\]

**输出：**6

**解释：**

- 原始脉冲值为 `1 - 5 + 2 = -2`。
- 将子数组 `nums[0..1]` 从 `[1, 5]` 循环左移为 `[5, 1]`。
- 得到的数组为 `[5, 1, 2]`，其脉冲值为 `5 - 1 + 2 = 6`，这是可能的最大值。

**示例 2：**

**输入：**nums = \[6,4,3\]

**输出：**7

**解释：**

- 原始脉冲值为 `6 - 4 + 3 = 5`。
- 将子数组 `nums[1..2]` 从 `[4, 3]` 循环左移为 `[3, 4]`。
- 得到的数组为 `[6, 3, 4]`，其脉冲值为 `6 - 3 + 4 = 7`，这是可能的最大值。

**示例 3：**

**输入：**nums = \[9,7\]

**输出：**2

**解释：**

原始脉冲值为 `9 - 7 = 2`，已经是最大值。因此，不需要进行旋转操作。

**提示：**

- `1 <= n == nums.length <= 105`
- `-109 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums` of length `n`.

Define the **pulse value** of an integer array `arr` as the **alternating sum** starting at index 0: `pulse(arr) = arr[0] - arr[1] + arr[2] - arr[3] + ...`.

You may perform **at most** one operation on `nums`:

- Choose two indices `l` and `r` such that `0 <= l < r < n`.
- **Left-rotate** the subarray `nums[l..r]` by **exactly** one position. For example, `[a, b, c, d]` becomes `[b, c, d, a]`.

Return the **maximum pulse value** that can be obtained after performing **at most** one such operation.

**Example 1:**

**Input:** nums = \[1,5,2\]

**Output:** 6

**Explanation:**

- The original pulse value is `1 - 5 + 2 = -2`.
- Rotate the subarray `nums[0..1]` from `[1, 5]` to `[5, 1]`.
- The resulting array is `[5, 1, 2]` and its pulse value is `5 - 1 + 2 = 6`, which is the maximum possible.

**Example 2:**

**Input:** nums = \[6,4,3\]

**Output:** 7

**Explanation:**

- The original pulse value is `6 - 4 + 3 = 5`.
- Rotate the subarray `nums[1..2]` from `[4, 3]` to `[3, 4]`.
- The resulting array is `[6, 3, 4]` and its pulse value is `6 - 3 + 4 = 7`, which is the maximum possible.

**Example 3:**

**Input:** nums = \[9,7\]

**Output:** 2

**Explanation:**

The original pulse value is `9 - 7 = 2`, which is already maximum. Thus, no rotation is required.

**Constraints:**

- `1 <= n == nums.length <= 105`
- `-109 <= nums[i] <= 109`

## Hints

- After rotating `nums[l..r]`, every element originally at an index from `l + 1` through `r` changes its contribution's sign. The element `nums[l]` moves to index `r`.
- Let `P[t]` be the alternating sum of the first `t` elements, with `P[0] = 0`. The change in pulse value is `2 * (P[l + 1] - P[r + 1])` when `l` and `r` have the same parity, and `2 * (P[l] - P[r + 1])` otherwise.
- Scan `r` from left to right. Among indices `l < r`, maintain the maximum values of `P[l]` and `P[l + 1]` separately for each parity of `l`. Use these maxima to find the best gain in constant time per index, allowing a gain of zero for skipping the operation.

## Similar Questions

- [最大交替子数组和](https://leetcode.cn/problems/maximum-alternating-subarray-sum/) (Medium)
- [一次删除后的最大交替子数组和](https://leetcode.cn/problems/maximum-alternating-subarray-sum-with-one-deletion/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxValue(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxValue(vector<int>& nums) {
        
    }
};
```
