---
id: "3201"
slug: "find-the-maximum-length-of-valid-subsequence-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 54.06628546651852
likes: 37
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-maximum-length-of-valid-subsequence-i/"
leetcode_com_url: "https://leetcode.com/problems/find-the-maximum-length-of-valid-subsequence-i/"
---

# 3201. 找出有效子序列的最大长度 I / Find the Maximum Length of Valid Subsequence I

## 中文题目

给你一个整数数组 `nums`。

`nums` 的子序列 `sub` 的长度为 `x` ，如果其满足以下条件，则称其为 **有效子序列**：

- `(sub[0] + sub[1]) % 2 == (sub[1] + sub[2]) % 2 == ... == (sub[x - 2] + sub[x - 1]) % 2`

返回 `nums` 的 **最长的有效子序列** 的长度。

**示例 1：**

**输入：** nums = \[1,2,3,4\]

**输出：** 4

**解释：**

最长的有效子序列是 `[1, 2, 3, 4]`。

**示例 2：**

**输入：** nums = \[1,2,1,1,2,1,2\]

**输出：** 6

**解释：**

最长的有效子序列是 `[1, 2, 1, 2, 1, 2]`。

**示例 3：**

**输入：** nums = \[1,3\]

**输出：** 2

**解释：**

最长的有效子序列是 `[1, 3]`。

**提示：**

- `2 <= nums.length <= 2 * 105`
- `1 <= nums[i] <= 107`

## English Statement

You are given an integer array `nums`.

A subsequence `sub` of `nums` with length `x` is called **valid** if it satisfies:

- `(sub[0] + sub[1]) % 2 == (sub[1] + sub[2]) % 2 == ... == (sub[x - 2] + sub[x - 1]) % 2.`

Return the length of the **longest** **valid** subsequence of `nums`.

**Example 1:**

**Input:** nums = \[1,2,3,4\]

**Output:** 4

**Explanation:**

The longest valid subsequence is `[1, 2, 3, 4]`.

**Example 2:**

**Input:** nums = \[1,2,1,1,2,1,2\]

**Output:** 6

**Explanation:**

The longest valid subsequence is `[1, 2, 1, 2, 1, 2]`.

**Example 3:**

**Input:** nums = \[1,3\]

**Output:** 2

**Explanation:**

The longest valid subsequence is `[1, 3]`.

**Constraints:**

- `2 <= nums.length <= 2 * 105`
- `1 <= nums[i] <= 107`

## Hints

- The possible sequence either contains all even elements, all odd elements, alternate even odd, or alternate odd even elements.
- Considering only the parity of elements, there are only 4 possibilities and we can try all of them.
- When selecting an element with any parity, try to select the earliest one.

## Similar Questions

- [最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence/) (Medium)
- [和为目标值的最长子序列的长度](https://leetcode.cn/problems/length-of-the-longest-subsequence-that-sums-to-target/) (Medium)
- [找出有效子序列的最大长度 III](https://leetcode.cn/problems/find-the-maximum-length-of-valid-subsequence-iii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maximumLength(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumLength(vector<int>& nums) {
        
    }
};
```
