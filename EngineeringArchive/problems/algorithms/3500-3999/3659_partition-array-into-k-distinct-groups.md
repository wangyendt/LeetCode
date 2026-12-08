---
id: "3659"
slug: "partition-array-into-k-distinct-groups"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 49.016870273414774
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/partition-array-into-k-distinct-groups/"
leetcode_com_url: "https://leetcode.com/problems/partition-array-into-k-distinct-groups/"
---

# 3659. 数组元素分组 / Partition Array Into K-Distinct Groups

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。

请你判断是否可以将 `nums` 中的所有元素分成一个或多个组，使得：

- 每个组 **恰好** 包含 `k` 个元素。
- 每组中的元素 **互不相同**。
- `nums` 中的每个元素 **必须** 被分配到 **恰好一个** 组中。

如果可以完成这样的分组，返回 `true`；否则，返回 `false`。

**示例 1：**

**输入：** nums = \[1,2,3,4\], k = 2

**输出：** true

**解释：**

一种可能的分组方式是分成 2 组：

- 组 1：`[1, 2]`
- 组 2：`[3, 4]`

每个组包含 `k = 2` 个不同的元素，并且所有元素都被恰好使用一次。

**示例 2：**

**输入：** nums = \[3,5,2,2\], k = 2

**输出：** true

**解释：**

一种可能的分组方式是分成 2 组：

- 组 1：`[2, 3]`
- 组 2：`[2, 5]`

每个组包含 `k = 2` 个不同的元素，并且所有元素都被恰好使用一次。

**示例 3：**

**输入：** nums = \[1,5,2,3\], k = 3

**输出：** false

**解释：**

无法用所有值恰好一次性组成含有 `k = 3` 个不同元素的组。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= k <= nums.length`

## English Statement

You are given an integer array `nums` and an integer `k`.

Your task is to determine whether it is possible to partition all elements of `nums` into one or more groups such that:

- Each group contains **exactly** `k` elements.
- All elements in each group are **distinct**.
- Each element in `nums` must be assigned to **exactly** one group.

Return `true` if such a partition is possible, otherwise return `false`.

**Example 1:**

**Input:** nums = \[1,2,3,4\], k = 2

**Output:** true

**Explanation:**

One possible partition is to have 2 groups:

- Group 1: `[1, 2]`
- Group 2: `[3, 4]`

Each group contains `k = 2` distinct elements, and all elements are used exactly once.

**Example 2:**

**Input:** nums = \[3,5,2,2\], k = 2

**Output:** true

**Explanation:**

One possible partition is to have 2 groups:

- Group 1: `[2, 3]`
- Group 2: `[2, 5]`

Each group contains `k = 2` distinct elements, and all elements are used exactly once.

**Example 3:**

**Input:** nums = \[1,5,2,3\], k = 3

**Output:** false

**Explanation:**

We cannot form groups of `k = 3` distinct elements using all values exactly once.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `​​​​​​​1 <= k <= nums.length`

## Hints

- Think about how many groups of size `k` you need to form.
- Each group must contain exactly `k` distinct elements.
- If any element appears more times than the number of groups `groups`, it cannot be placed uniquely in each group.
- Use a frequency map `freq` to count the occurrences of each element.
- If the total number of elements `n` is not divisible by `k`, partitioning is impossible.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def partitionArray(self, nums: List[int], k: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool partitionArray(vector<int>& nums, int k) {
        
    }
};
```
