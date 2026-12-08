---
id: "3912"
slug: "valid-elements-in-an-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 61.881838074398246
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/valid-elements-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/valid-elements-in-an-array/"
---

# 3912. 数组中的有效元素 / Valid Elements in an Array

## 中文题目

给你一个整数数组 `nums`。

如果元素 `nums[i]` 满足以下 **至少一个** 条件，则认为它是 **有效** 元素：

- 它 **严格大于** 其左侧的所有元素。
- 它 **严格大于** 其右侧的所有元素。

第一个元素和最后一个元素始终有效。

返回所有有效元素组成的数组，顺序与它们在 `nums` 中出现的顺序相同。

**示例 1：**

**输入：** nums = \[1,2,4,2,3,2\]

**输出：** \[1,2,4,3,2\]

**解释：**

- `nums[0]` 和 `nums[5]` 始终有效。
- `nums[1]` 和 `nums[2]` 都严格大于其左侧的所有元素。
- `nums[4]` 严格大于其右侧的所有元素。
- 因此，答案为 `[1, 2, 4, 3, 2]`。

**示例 2：**

**输入：** nums = \[5,5,5,5\]

**输出：** \[5,5\]

**解释：**

- 第一个元素和最后一个元素始终有效。
- 其他元素既不严格大于其左侧的所有元素，也不严格大于其右侧的所有元素。
- 因此，答案为 `[5, 5]`。

**示例 3：**

**输入：** nums = \[1\]

**输出：** \[1\]

**解释：**

由于数组中只有一个元素，它始终有效。因此，答案为 `[1]`。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums`.

An element `nums[i]` is considered **valid** if it satisfies **at least** one of the following conditions:

- It is **strictly greater** than every element to its left.
- It is **strictly greater** than every element to its right.

The first and last elements are always valid.

Return an array of all valid elements in the same order as they appear in `nums`.

**Example 1:**

**Input:** nums = \[1,2,4,2,3,2\]

**Output:** \[1,2,4,3,2\]

**Explanation:**

- `nums[0]` and `nums[5]` are always valid.
- `nums[1]` and `nums[2]` are strictly greater than every element to their left.
- `nums[4]` is strictly greater than every element to its right.
- Thus, the answer is `[1, 2, 4, 3, 2]`.

**Example 2:**

**Input:** nums = \[5,5,5,5\]

**Output:** \[5,5\]

**Explanation:**

- The first and last elements are always valid.
- No other elements are strictly greater than all elements to their left or to their right.
- Thus, the answer is `[5, 5]`.

**Example 3:**

**Input:** nums = \[1\]

**Output:** \[1\]

**Explanation:**

Since there is only one element, it is always valid. Thus, the answer is `[1]`.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- Precompute the maximum left and right for each index.
- The first and last are always valid.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findValidElements(self, nums: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findValidElements(vector<int>& nums) {
        
    }
};
```
