---
id: "3978"
slug: "unique-middle-element"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","counting"]
ac_rate: 78.41020608439646
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/unique-middle-element/"
leetcode_com_url: "https://leetcode.com/problems/unique-middle-element/"
---

# 3978. 唯一中间元素 / Unique Middle Element

## 中文题目

给你一个长度为奇数 `n` 的整数数组 `nums` 。

如果 `nums` 的下标中间元素在数组中 **恰好** 出现一次，返回 `true` 。否则返回 `false` 。

**示例 1：**

**输入：** nums = \[1,2,3\]

**输出：** true

**解释：**

`nums` 的中间元素是 2 ，它恰好出现一次。

因此，答案为 `true` 。

**示例 2：**

**输入：** nums = \[1,2,2\]

**输出：** false

**解释：**

`nums` 的中间元素是 2 ，它出现了两次。

因此，答案为 `false` 。

**提示：**

- `1 <= n == nums.length <= 100`
- `n` 是奇数。
- `1 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums` of odd length `n`.

Return `true` if the middle element of `nums` appears **exactly** once in the array. Otherwise return `false`.

**Example 1:**

**Input:** nums = \[1,2,3\]

**Output:** true

**Explanation:**

The middle element of `nums` is 2, which appears exactly once.

Thus, the answer is `true`.

**Example 2:**

**Input:** nums = \[1,2,2\]

**Output:** false

**Explanation:**

The middle element of `nums` is 2, which appears twice.

Thus, the answer is `false`.

**Constraints:**

- `1 <= n == nums.length <= 100`
- `n` is odd.
- `1 <= nums[i] <= 100`

## Hints

- The middle index is `nums.length / 2`.
- Count how many times `nums[nums.length / 2]` appears in `nums`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def isMiddleElementUnique(self, nums: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isMiddleElementUnique(vector<int>& nums) {
        
    }
};
```
