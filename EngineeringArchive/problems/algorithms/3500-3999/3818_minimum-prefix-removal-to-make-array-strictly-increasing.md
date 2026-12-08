---
id: "3818"
slug: "minimum-prefix-removal-to-make-array-strictly-increasing"
difficulty: "Medium"
category: "Algorithms"
tags: ["array"]
ac_rate: 77.97379032258064
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-prefix-removal-to-make-array-strictly-increasing/"
leetcode_com_url: "https://leetcode.com/problems/minimum-prefix-removal-to-make-array-strictly-increasing/"
---

# 3818. 移除前缀使数组严格递增 / Minimum Prefix Removal to Make Array Strictly Increasing

## 中文题目

给你一个整数数组 `nums`。

你需要从 `nums` 中 **恰好** 移除一个前缀（可以为空）。

返回一个整数，表示被移除的前缀的 **最小** 长度，使得剩余的数组 **严格递增** 。

数组的 **前缀** 是从数组的起始位置开始，一直延伸到任意位置的子数组。

如果一个数组的每个元素都严格大于它的前一个元素（若存在），则称该数组 **严格递增** 。

**示例 1：**

**输入：** nums = \[1,-1,2,3,3,4,5\]

**输出：** 4

**解释：**

移除前缀 `prefix = [1, -1, 2, 3]` 后，剩余数组为 `[3, 4, 5]`，严格递增。

**示例 2：**

**输入：** nums = \[4,3,-2,-5\]

**输出：** 3

**解释：**

移除前缀 `prefix = [4, 3, -2]` 后，剩余数组为 `[-5]`，严格递增。

**示例 3：**

**输入：** nums = \[1,2,3,4\]

**输出：** 0

**解释：**

数组 `nums = [1, 2, 3, 4]` 已经是严格递增的，因此移除空前缀即可。

**提示：**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109​​​​​​​`

## English Statement

You are given an integer array `nums`.

You need to remove **exactly** one prefix (possibly empty) from nums.

Return an integer denoting the **minimum** length of the removed prefix such that the remaining array is **strictly increasing**.

**Example 1:**

**Input:** nums = \[1,-1,2,3,3,4,5\]

**Output:** 4

**Explanation:**

Removing the `prefix = [1, -1, 2, 3]` leaves the remaining array `[3, 4, 5]` which is strictly increasing.

**Example 2:**

**Input:** nums = \[4,3,-2,-5\]

**Output:** 3

**Explanation:**

Removing the `prefix = [4, 3, -2]` leaves the remaining array `[-5]` which is strictly increasing.

**Example 3:**

**Input:** nums = \[1,2,3,4\]

**Output:** 0

**Explanation:**

The array `nums = [1, 2, 3, 4]` is already strictly increasing so removing an empty prefix is sufficient.

**Constraints:**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109​​​​​​​`

## Hints

- Find the first index `i` from the right such that `nums[i] >= nums[i + 1]`.
- If such an index exists, the answer is `i + 1`; otherwise, the array is already strictly increasing.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumPrefixLength(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumPrefixLength(vector<int>& nums) {
        
    }
};
```
