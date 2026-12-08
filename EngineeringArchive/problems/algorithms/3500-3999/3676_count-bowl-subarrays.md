---
id: "3676"
slug: "count-bowl-subarrays"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array","monotonic-stack"]
ac_rate: 50.864962561321974
likes: 17
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-bowl-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/count-bowl-subarrays/"
---

# 3676. 碗子数组的数目 / Count Bowl Subarrays

## 中文题目

给你一个整数数组 `nums`，包含 **互不相同** 的元素。

`nums` 的一个子数组 `nums[l...r]` 被称为 **碗（bowl）**，如果它满足以下条件：

- 子数组的长度至少为 3。也就是说，`r - l + 1 >= 3`。
- 其两端元素的 **最小值** **严格大于** 中间所有元素的 **最大值**。也就是说，`min(nums[l], nums[r]) > max(nums[l + 1], ..., nums[r - 1])`。

返回 `nums` 中 **碗** 子数组的数量。

**子数组** 是数组中连续的元素序列。

**示例 1:**

**输入:** nums = \[2,5,3,1,4\]

**输出:** 2

**解释:**

碗子数组是 `[3, 1, 4]` 和 `[5, 3, 1, 4]`。

- `[3, 1, 4]` 是一个碗，因为 `min(3, 4) = 3 > max(1) = 1`。
- `[5, 3, 1, 4]` 是一个碗，因为 `min(5, 4) = 4 > max(3, 1) = 3`。

**示例 2:**

**输入:** nums = \[5,1,2,3,4\]

**输出:** 3

**解释:**

碗子数组是 `[5, 1, 2]`、`[5, 1, 2, 3]` 和 `[5, 1, 2, 3, 4]`。

**示例 3:**

**输入:** nums = \[1000000000,999999999,999999998\]

**输出:** 0

**解释:**

没有子数组是碗。

**提示:**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `nums` 由不同的元素组成。

## English Statement

You are given an integer array `nums` with **distinct** elements.

A subarray `nums[l...r]` of `nums` is called a **bowl** if:

- The subarray has length at least 3. That is, `r - l + 1 >= 3`.
- The **minimum** of its two ends is **strictly greater** than the **maximum** of all elements in between. That is, `min(nums[l], nums[r]) > max(nums[l + 1], ..., nums[r - 1])`.

Return the number of **bowl** subarrays in `nums`.

**Example 1:**

**Input:** nums = \[2,5,3,1,4\]

**Output:** 2

**Explanation:**

The bowl subarrays are `[3, 1, 4]` and `[5, 3, 1, 4]`.

- `[3, 1, 4]` is a bowl because `min(3, 4) = 3 > max(1) = 1`.
- `[5, 3, 1, 4]` is a bowl because `min(5, 4) = 4 > max(3, 1) = 3`.

**Example 2:**

**Input:** nums = \[5,1,2,3,4\]

**Output:** 3

**Explanation:**

The bowl subarrays are `[5, 1, 2]`, `[5, 1, 2, 3]` and `[5, 1, 2, 3, 4]`.

**Example 3:**

**Input:** nums = \[1000000000,999999999,999999998\]

**Output:** 0

**Explanation:**

No subarray is a bowl.

**Constraints:**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 109`
- `nums` consists of distinct elements.

## Hints

- Use monotonic stacks to find nearest greater elements on both sides.
- The bowl condition depends on comparing both ends with the maximum of the middle - avoid recomputing max by preprocessing.
- Think in terms of "valid endpoints" rather than enumerating all subarrays.
- There's symmetry: you can check both (left endpoint is smaller) and (right endpoint is smaller) cases separately.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def bowlSubarrays(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long bowlSubarrays(vector<int>& nums) {
        
    }
};
```
