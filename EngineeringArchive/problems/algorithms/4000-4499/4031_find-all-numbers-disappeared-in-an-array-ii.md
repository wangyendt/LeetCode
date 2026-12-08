---
id: "4031"
slug: "find-all-numbers-disappeared-in-an-array-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","sorting"]
ac_rate: 55.04737014047697
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-all-numbers-disappeared-in-an-array-ii/"
leetcode_com_url: "https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array-ii/"
---

# 4031. 找到所有数组中消失的数字 II / Find All Numbers Disappeared in an Array II

## 中文题目

给你一个整数数组 `nums`，以及两个整数 `lower` 和 `upper`。

如果一个整数位于区间 `[lower, upper]` 内（包含两个端点），但没有出现在 `nums` 中，则称其为 **缺失整数** 。

返回一个二维整数数组，其中每个元素的形式为 `[start, end]`，表示一段由缺失整数组成的 **连续区间** 。请按 **递增** 顺序返回这些区间。如果不存在缺失整数，则返回空数组。

**注意：**连续的缺失整数应合并为同一个区间。

**示例 1：**

**输入：** nums = \[3,9,7\], lower = 1, upper = 12

**输出：** \[\[1,2\],\[4,6\],\[8,8\],\[10,12\]\]

**解释：**

- 缺失整数为 `[1, 2, 4, 5, 6, 8, 10, 11, 12]`。
- 将这些缺失整数合并成最少数量的连续区间后，得到 `[1, 2]`、`[4, 6]`、`[8, 8]` 和 `[10, 12]`。
- 因此，答案为 `[[1, 2], [4, 6], [8, 8], [10, 12]]`。

**示例 2：**

**输入：** nums = \[1,1\], lower = 5, upper = 7

**输出：** \[\[5,7\]\]

**解释：**

- 缺失整数为 `[5, 6, 7]`。
- 将这些缺失整数合并成最少数量的连续区间后，得到 `[5, 7]`。
- 因此，答案为 `[[5, 7]]`。

**示例 3：**

**输入：** nums = \[2,3,5\], lower = 2, upper = 3

**输出：** \[\]

**解释：**

- 不存在缺失整数。
- 因此，答案为 `[]`。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= lower <= upper <= 105`

## English Statement

You are given an integer array `nums` and two integers `lower` and `upper`.

A **missing integer** is an integer in the inclusive range `[lower, upper]` that does not appear in `nums`.

Return a 2D integer array where each element is of the form `[start, end]`, representing a **contiguous** range of missing integers. Return the ranges in **increasing** order. If there are no missing integers, return an empty array.

**Note:** Consecutive missing integers should be grouped into a single range.

**Example 1:**

**Input:** nums = \[3,9,7\], lower = 1, upper = 12

**Output:** \[\[1,2\],\[4,6\],\[8,8\],\[10,12\]\]

**Explanation:**

- The missing integers are `[1, 2, 4, 5, 6, 8, 10, 11, 12]`.
- Grouping the missing integers into the minimum number of contiguous ranges, we get `[1, 2]`, `[4, 6]`, `[8, 8]`, and `[10, 12]`.
- Therefore, the answer is `[[1, 2], [4, 6], [8, 8], [10, 12]]`.

**Example 2:**

**Input:** nums = \[1,1\], lower = 5, upper = 7

**Output:** \[\[5,7\]\]

**Explanation:**

- The missing integers are `[5, 6, 7]`.
- Grouping the missing integers into the minimum number of contiguous ranges, we get `[5, 7]`.
- Therefore, the answer is `[[5, 7]]`.

**Example 3:**

**Input:** nums = \[2,3,5\], lower = 2, upper = 3

**Output:** \[\]

**Explanation:**

- There are no missing integers.
- Therefore, the answer is `[]`.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= lower <= upper <= 105`

## Hints

- Mark which integers in `[lower, upper]` appear in `nums`, then scan the range and group each maximal consecutive sequence of unmarked integers.

## Similar Questions

- [找到所有数组中消失的数字](https://leetcode.cn/problems/find-all-numbers-disappeared-in-an-array/) (Easy)
- [找到所有数组中消失的数字 III](https://leetcode.cn/problems/find-all-numbers-disappeared-in-an-array-iii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def findDisappearedNumbers(self, nums: list[int], lower: int, upper: int) -> list[list[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> findDisappearedNumbers(vector<int>& nums, int lower, int upper) {
        
    }
};
```
