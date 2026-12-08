---
id: "3362"
slug: "zero-array-transformation-iii"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","two-pointers","prefix-sum","sorting","heap-priority-queue"]
ac_rate: 59.0242912926619
likes: 57
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/zero-array-transformation-iii/"
leetcode_com_url: "https://leetcode.com/problems/zero-array-transformation-iii/"
---

# 3362. 零数组变换 III / Zero Array Transformation III

## 中文题目

给你一个长度为 `n` 的整数数组 `nums` 和一个二维数组 `queries` ，其中 `queries[i] = [li, ri]` 。

每一个 `queries[i]` 表示对于 `nums` 的以下操作：

- 将 `nums` 中下标在范围 `[li, ri]` 之间的每一个元素 **最多** 减少 1 。
- 坐标范围内每一个元素减少的值相互 **独立** 。

**零数组** 指的是一个数组里所有元素都等于 0 。

请你返回 **最多** 可以从 `queries` 中删除多少个元素，使得 `queries` 中剩下的元素仍然能将 `nums` 变为一个 **零数组** 。如果无法将 `nums` 变为一个 **零数组** ，返回 -1 。

**示例 1：**

**输入：**nums = \[2,0,2\], queries = \[\[0,2\],\[0,2\],\[1,1\]\]

**输出：**1

**解释：**

删除 `queries[2]` 后，`nums` 仍然可以变为零数组。

- 对于 `queries[0]` ，将 `nums[0]` 和 `nums[2]` 减少 1 ，将 `nums[1]` 减少 0 。
- 对于 `queries[1]` ，将 `nums[0]` 和 `nums[2]` 减少 1 ，将 `nums[1]` 减少 0 。

**示例 2：**

**输入：**nums = \[1,1,1,1\], queries = \[\[1,3\],\[0,2\],\[1,3\],\[1,2\]\]

**输出：**2

**解释：**

可以删除 `queries[2]` 和 `queries[3]` 。

**示例 3：**

**输入：**nums = \[1,2,3,4\], queries = \[\[0,3\]\]

**输出：**-1

**解释：**

`nums` 无法通过 `queries` 变成零数组。

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 105`
- `1 <= queries.length <= 105`
- `queries[i].length == 2`
- `0 <= li <= ri < nums.length`

## English Statement

You are given an integer array `nums` of length `n` and a 2D array `queries` where `queries[i] = [li, ri]`.

Each `queries[i]` represents the following action on `nums`:

- Decrement the value at each index in the range `[li, ri]` in `nums` by **at most** 1.
- The amount by which the value is decremented can be chosen **independently** for each index.

A **Zero Array** is an array with all its elements equal to 0.

Return the **maximum** number of elements that can be removed from `queries`, such that `nums` can still be converted to a **zero array** using the *remaining* queries. If it is not possible to convert `nums` to a **zero array**, return -1.

**Example 1:**

**Input:** nums = \[2,0,2\], queries = \[\[0,2\],\[0,2\],\[1,1\]\]

**Output:** 1

**Explanation:**

After removing `queries[2]`, `nums` can still be converted to a zero array.

- Using `queries[0]`, decrement `nums[0]` and `nums[2]` by 1 and `nums[1]` by 0.
- Using `queries[1]`, decrement `nums[0]` and `nums[2]` by 1 and `nums[1]` by 0.

**Example 2:**

**Input:** nums = \[1,1,1,1\], queries = \[\[1,3\],\[0,2\],\[1,3\],\[1,2\]\]

**Output:** 2

**Explanation:**

We can remove `queries[2]` and `queries[3]`.

**Example 3:**

**Input:** nums = \[1,2,3,4\], queries = \[\[0,3\]\]

**Output:** -1

**Explanation:**

`nums` cannot be converted to a zero array even after using all the queries.

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 105`
- `1 <= queries.length <= 105`
- `queries[i].length == 2`
- `0 <= li <= ri < nums.length`

## Hints

- Sort the queries.
- We need to greedily pick the queries with farthest ending point first.

## Similar Questions

- [航班预订统计](https://leetcode.cn/problems/corporate-flight-bookings/) (Medium)
- [使数组互补的最少操作次数](https://leetcode.cn/problems/minimum-moves-to-make-array-complementary/) (Medium)
- [零数组变换 IV](https://leetcode.cn/problems/zero-array-transformation-iv/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxRemoval(self, nums: List[int], queries: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxRemoval(vector<int>& nums, vector<vector<int>>& queries) {
        
    }
};
```
