---
id: "3969"
slug: "valid-subarrays-with-matching-sum-digits-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","enumeration","prefix-sum","sliding-window"]
ac_rate: 54.716981132075475
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/valid-subarrays-with-matching-sum-digits-i/"
leetcode_com_url: "https://leetcode.com/problems/valid-subarrays-with-matching-sum-digits-i/"
---

# 3969. 求和后首尾数字相同的有效子数组 I / Valid Subarrays With Matching Sum Digits I

## 中文题目

给你一个整数数组 `nums` 和一个整数数字 `x`。

如果一个 **子数组** `nums[l..r]` 的元素和同时满足以下两个条件，则认为该子数组是 **有效子数组**：

- 该和的首位数字等于 `x`。
- 该和的末位数字等于 `x`。

返回有效子数组的数量。

**子数组** 是数组中一个连续**、非空** 的元素序列。

**示例 1：**

**输入：** nums = \[1,100,1\], x = 1

**输出：** 4

**解释：**

有效子数组为：

- `nums[0..0]`：`sum = 1`
- `nums[0..1]`：`sum = 1 + 100 = 101`
- `nums[1..2]`：`sum = 100 + 1 = 101`
- `nums[2..2]`：`sum = 1`

因此，答案为 4。

**示例 2：**

**输入：** nums = \[1\], x = 2

**输出：** 0

**解释：**

唯一的子数组是 `nums[0..0]`，其和为 1，不满足条件。

因此，答案为 0。

**提示：**

- `1 <= nums.length <= 1500`
- `1 <= nums[i] <= 109`
- `1 <= x <= 9`

## English Statement

You are given an integer array `nums` and an integer digit `x`.

A **subarray** `nums[l..r]` is considered **valid** if the sum of its elements satisfies both of the following conditions:

- The first digit of the sum is equal to `x`.
- The last digit of the sum is equal to `x`.

Return the number of valid subarrays.

**Example 1:**

**Input:** nums = \[1,100,1\], x = 1

**Output:** 4

**Explanation:**

The valid subarrays are:

- `nums[0..0]`: `sum = 1`
- `nums[0..1]`: `sum = 1 + 100 = 101`
- `nums[1..2]`: `sum = 100 + 1 = 101`
- `nums[2..2]`: `sum = 1`

Thus, the answer is 4.

**Example 2:**

**Input:** nums = \[1\], x = 2

**Output:** 0

**Explanation:**

The only subarray is `nums[0..0]` with a sum of 1, which does not satisfy the conditions.

Thus, the answer is 0.

**Constraints:**

- `1 <= nums.length <= 1500`
- `1 <= nums[i] <= 109`
- `1 <= x <= 9`

## Hints

- Enumerate all subarrays with two loops. Since `nums.length <= 1500`, checking all `O(n2)` subarrays is acceptable.
- You can use prefix sums so the sum of any `nums[l..r]` can be computed in constant time. Alternatively, you can enumerate the starting index `i`, then extend the ending index `j` while maintaining the running sum of `nums[i..j]`.
- For each subarray sum, check whether its last digit is `x`, then repeatedly divide by 10 to get its first digit.

## Similar Questions

- [求和后首尾数字相同的有效子数组 II](https://leetcode.cn/problems/valid-subarrays-with-matching-sum-digits-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countValidSubarrays(self, nums: list[int], x: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countValidSubarrays(vector<int>& nums, int x) {
        
    }
};
```
