---
id: "3187"
slug: "peaks-in-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["binary-indexed-tree","segment-tree","array"]
ac_rate: 31.76349052017501
likes: 19
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/peaks-in-array/"
leetcode_com_url: "https://leetcode.com/problems/peaks-in-array/"
---

# 3187. 数组中的峰值 / Peaks in Array

## 中文题目

数组 `arr` 中 **大于** 前面和后面相邻元素的元素被称为 **峰值** 元素。

给你一个整数数组 `nums` 和一个二维整数数组 `queries` 。

你需要处理以下两种类型的操作：

- `queries[i] = [1, li, ri]` ，求出子数组 `nums[li..ri]` 中 **峰值** 元素的数目。
- `queries[i] = [2, indexi, vali]` ，将 `nums[indexi]` 变为 `vali` 。

请你返回一个数组 `answer` ，它依次包含每一个第一种操作的答案。

**注意：**

- 子数组中 **第一个** 和 **最后一个** 元素都 **不是** 峰值元素。

**示例 1：**

**输入：**nums = \[3,1,4,2,5\], queries = \[\[2,3,4\],\[1,0,4\]\]

**输出：**\[0\]

**解释：**

第一个操作：我们将 `nums[3]` 变为 4 ，`nums` 变为 `[3,1,4,4,5]` 。

第二个操作：`[3,1,4,4,5]` 中峰值元素的数目为 0 。

**示例 2：**

**输入：**nums = \[4,1,4,2,1,5\], queries = \[\[2,2,4\],\[1,0,2\],\[1,0,4\]\]

**输出：**\[0,1\]

**解释：**

第一个操作：`nums[2]` 变为 4 ，它已经是 4 了，所以保持不变。

第二个操作：`[4,1,4]` 中峰值元素的数目为 0 。

第三个操作：第二个 4 是 `[4,1,4,2,1]` 中的峰值元素。

**提示：**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= queries.length <= 105`
- `queries[i][0] == 1` 或者 `queries[i][0] == 2`
- 对于所有的 `i` ，都有：

  - `queries[i][0] == 1` ：`0 <= queries[i][1] <= queries[i][2] <= nums.length - 1`
  - `queries[i][0] == 2` ：`0 <= queries[i][1] <= nums.length - 1`, `1 <= queries[i][2] <= 105`

## English Statement

A **peak** in an array `arr` is an element that is **greater** than its previous and next element in `arr`.

You are given an integer array `nums` and a 2D integer array `queries`.

You have to process queries of two types:

- `queries[i] = [1, li, ri]`, determine the count of **peak** elements in the subarray `nums[li..ri]`.
- `queries[i] = [2, indexi, vali]`, change `nums[indexi]` to `vali`.

Return an array `answer` containing the results of the queries of the first type in order.

**Notes:**

- The **first** and the **last** element of an array or a subarray **cannot** be a peak.

**Example 1:**

**Input:** nums = \[3,1,4,2,5\], queries = \[\[2,3,4\],\[1,0,4\]\]

**Output:** \[0\]

**Explanation:**

First query: We change `nums[3]` to 4 and `nums` becomes `[3,1,4,4,5]`.

Second query: The number of peaks in the `[3,1,4,4,5]` is 0.

**Example 2:**

**Input:** nums = \[4,1,4,2,1,5\], queries = \[\[2,2,4\],\[1,0,2\],\[1,0,4\]\]

**Output:** \[0,1\]

**Explanation:**

First query: `nums[2]` should become 4, but it is already set to 4.

Second query: The number of peaks in the `[4,1,4]` is 0.

Third query: The second 4 is a peak in the `[4,1,4,2,1]`.

**Constraints:**

- `3 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= queries.length <= 105`
- `queries[i][0] == 1` or `queries[i][0] == 2`
- For all `i` that:

  - `queries[i][0] == 1`: `0 <= queries[i][1] <= queries[i][2] <= nums.length - 1`
  - `queries[i][0] == 2`: `0 <= queries[i][1] <= nums.length - 1`, `1 <= queries[i][2] <= 105`

## Hints

- Let `p[i]` be whether `nums[i]` is a peak in the original array. Namely `p[i] = nums[i] > nums[i - 1] && nums[i] > nums[i + 1]`.
- Updating `nums[i]`, only affects `p[i]`, `p[i - 1]` and `p[i + 1]`. We can recalculate the 3 values in constant time.
- The answer for `[li, ri]` is `p[li + 1] + p[li + 2] + … + p[ri - 1]` (note that `li` and `ri` are not included).
- Use some data structures (i.e. segment tree or binary indexed tree) to maintain the subarray sum efficiently.

## Similar Questions

- [数组中的峰值 II](https://leetcode.cn/problems/peaks-in-array-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countOfPeaks(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> countOfPeaks(vector<int>& nums, vector<vector<int>>& queries) {
        
    }
};
```
