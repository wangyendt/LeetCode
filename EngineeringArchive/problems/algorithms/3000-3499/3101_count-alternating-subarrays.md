---
id: "3101"
slug: "count-alternating-subarrays"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 64.27451273243223
likes: 45
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-alternating-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/count-alternating-subarrays/"
---

# 3101. 交替子数组计数 / Count Alternating Subarrays

## 中文题目

给你一个二进制数组 `nums` 。

如果一个子数组中 **不存在** 两个 **相邻** 元素的值 **相同** 的情况，我们称这样的子数组为 **交替子数组** 。

返回数组 `nums` 中交替子数组的数量。

**示例 1：**

**输入：** nums = \[0,1,1,1\]

**输出：** 5

**解释：**

以下子数组是交替子数组：`[0]` 、`[1]` 、`[1]` 、`[1]` 以及 `[0,1]` 。

**示例 2：**

**输入：** nums = \[1,0,1,0\]

**输出：** 10

**解释：**

数组的每个子数组都是交替子数组。可以统计在内的子数组共有 10 个。

**提示：**

- `1 <= nums.length <= 105`
- `nums[i]` 不是 `0` 就是 `1` 。

## English Statement

You are given a binary array `nums`.

We call a subarray **alternating** if **no** two **adjacent** elements in the subarray have the **same** value.

Return *the number of alternating subarrays in* `nums`.

**Example 1:**

**Input:** nums = \[0,1,1,1\]

**Output:** 5

**Explanation:**

The following subarrays are alternating: `[0]`, `[1]`, `[1]`, `[1]`, and `[0,1]`.

**Example 2:**

**Input:** nums = \[1,0,1,0\]

**Output:** 10

**Explanation:**

Every subarray of the array is alternating. There are 10 possible subarrays that we can choose.

**Constraints:**

- `1 <= nums.length <= 105`
- `nums[i]` is either `0` or `1`.

## Hints

- Try using dynamic programming.
- Let `dp[i]` be the number of alternating subarrays ending at index `i`.
- The final answer is the sum of `dp[i]` over all indices `i` from `0` to `n - 1`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countAlternatingSubarrays(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countAlternatingSubarrays(vector<int>& nums) {
        
    }
};
```
