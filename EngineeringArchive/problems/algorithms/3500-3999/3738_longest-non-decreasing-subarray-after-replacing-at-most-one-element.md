---
id: "3738"
slug: "longest-non-decreasing-subarray-after-replacing-at-most-one-element"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 34.42839819204057
likes: 8
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/"
leetcode_com_url: "https://leetcode.com/problems/longest-non-decreasing-subarray-after-replacing-at-most-one-element/"
---

# 3738. 替换至多一个元素后最长非递减子数组 / Longest Non-Decreasing Subarray After Replacing at Most One Element

## 中文题目

给你一个整数数组 `nums`。

你被允许 **最多** 将数组中的一个元素替换为任何其他整数值。

返回在执行至多一次替换后，可以获得的 **最长非递减子数组** 的长度。

**子数组** 是数组中的一段连续的元素序列。

如果数组中的每个元素都大于或等于其前一个元素（如果存在），则称该数组为 **非递减** 的。

**示例 1:**

**输入:** nums = \[1,2,3,1,2\]

**输出:** 4

**解释:**

将 `nums[3] = 1` 替换为 3 得到数组 \[1, 2, 3, 3, 2\]。

最长非递减子数组是 \[1, 2, 3, 3\]，其长度为 4。

**示例 2:**

**输入:** nums = \[2,2,2,2,2\]

**输出:** 5

**解释:**

`nums` 中的所有元素都相等，因此它本身已是非递减的，整个 `nums` 构成一个长度为 5 的子数组。

**提示:**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

You are allowed to replace **at most** one element in the array with any other integer value of your choice.

Return the length of the **longest non-decreasing subarray** that can be obtained after performing at most one replacement.

An array is said to be **non-decreasing** if each element is greater than or equal to its previous one (if it exists).

**Example 1:**

**Input:** nums = \[1,2,3,1,2\]

**Output:** 4

**Explanation:**

Replacing `nums[3] = 1` with 3 gives the array \[1, 2, 3, 3, 2\].

The longest non-decreasing subarray is \[1, 2, 3, 3\], which has a length of 4.

**Example 2:**

**Input:** nums = \[2,2,2,2,2\]

**Output:** 5

**Explanation:**

All elements in `nums` are equal, so it is already non-decreasing and the entire `nums` forms a subarray of length 5.

**Constraints:**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`​​​​​​​

## Hints

- Use prefix and suffix arrays
- Create a prefix array where `pref[i]` denotes the maximum-length non-decreasing subarray ending at `i`
- Create a suffix array where `suff[i]` denotes the maximum-length non-decreasing subarray starting at `i`
- Let the initial maximum be `max(max(pref), max(suff))`
- For each index `i`, try to combine the prefix ending at `i - 1` and the suffix starting at `i + 1` if possible; also consider the maximum without combining them

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestSubarray(vector<int>& nums) {
        
    }
};
```
