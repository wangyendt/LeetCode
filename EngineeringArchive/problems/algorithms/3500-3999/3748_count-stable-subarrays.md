---
id: "3748"
slug: "count-stable-subarrays"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","binary-search","prefix-sum"]
ac_rate: 45.04384799362211
likes: 9
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-stable-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/count-stable-subarrays/"
---

# 3748. 统计稳定子数组的数目 / Count Stable Subarrays

## 中文题目

给你一个整数数组 `nums`。

如果 `nums` 的一个 **子数组** 中 **没有逆序对** ，即不存在满足 `i < j` 且 `nums[i] > nums[j]` 的下标对，则该子数组被称为 **稳定** 子数组。

同时给你一个长度为 `q` 的 **二维整数数组** `queries`，其中每个 `queries[i] = [li, ri]` 表示一个查询。对于每个查询 `[li, ri]`，请你计算完全包含在 `nums[li..ri]` 内的 **稳定子数组** 的数量。

返回一个长度为 `q` 的整数数组 `ans`，其中 `ans[i]` 是第 `i` 个查询的答案。

**注意**：

- **子数组** 是数组中一个连续且 **非空** 的元素序列。
- 单个元素的子数组被认为是稳定的。

**示例 1：**

**输入：**nums = \[3,1,2\], queries = \[\[0,1\],\[1,2\],\[0,2\]\]

**输出：**\[2,3,4\]

**解释：**

- 对于 `queries[0] = [0, 1]`，子数组为 `[nums[0], nums[1]] = [3, 1]`。

  - 稳定子数组包括 `[3]` 和 `[1]`。稳定子数组的总数为 2。
- 对于 `queries[1] = [1, 2]`，子数组为 `[nums[1], nums[2]] = [1, 2]`。

  - 稳定子数组包括 `[1]`、`[2]` 和 `[1, 2]`。稳定子数组的总数为 3。
- 对于 `queries[2] = [0, 2]`，子数组为 `[nums[0], nums[1], nums[2]] = [3, 1, 2]`。

  - 稳定子数组包括 `[3]`、`[1]`、`[2]` 和 `[1, 2]`。稳定子数组的总数为 4。

因此，`ans = [2, 3, 4]`。

**示例 2：**

**输入：**nums = \[2,2\], queries = \[\[0,1\],\[0,0\]\]

**输出：**\[3,1\]

**解释：**

- 对于 `queries[0] = [0, 1]`，子数组为 `[nums[0], nums[1]] = [2, 2]`。

  - 稳定子数组包括 `[2]`、`[2]` 和 `[2, 2]`。稳定子数组的总数为 3。
- 对于 `queries[1] = [0, 0]`，子数组为 `[nums[0]] = [2]`。

  - 稳定子数组包括 `[2]`。稳定子数组的总数为 1。

因此，`ans = [3, 1]`。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= queries.length <= 105`
- `queries[i] = [li, ri]`
- `0 <= li <= ri <= nums.length - 1`

## English Statement

You are given an integer array `nums`.

A **subarray** of `nums` is called **stable** if it contains **no inversions**, i.e., there is no pair of indices `i < j` such that `nums[i] > nums[j]`.

You are also given a **2D integer array** `queries` of length `q`, where each `queries[i] = [li, ri]` represents a query. For each query `[li, ri]`, compute the number of **stable subarrays** that lie entirely within the segment `nums[li..ri]`.

Return an integer array `ans` of length `q`, where `ans[i]` is the answer to the `ith` query.​​​​​​​​​​​​​​

**Note**:

- A single element subarray is considered stable.

**Example 1:**

**Input:** nums = \[3,1,2\], queries = \[\[0,1\],\[1,2\],\[0,2\]\]

**Output:** \[2,3,4\]

**Explanation:**​​​​​

- For `queries[0] = [0, 1]`, the subarray is `[nums[0], nums[1]] = [3, 1]`.

  - The stable subarrays are `[3]` and `[1]`. The total number of stable subarrays is 2.
- For `queries[1] = [1, 2]`, the subarray is `[nums[1], nums[2]] = [1, 2]`.

  - The stable subarrays are `[1]`, `[2]`, and `[1, 2]`. The total number of stable subarrays is 3.
- For `queries[2] = [0, 2]`, the subarray is `[nums[0], nums[1], nums[2]] = [3, 1, 2]`.

  - The stable subarrays are `[3]`, `[1]`, `[2]`, and `[1, 2]`. The total number of stable subarrays is 4.

Thus, `ans = [2, 3, 4]`.

**Example 2:**

**Input:** nums = \[2,2\], queries = \[\[0,1\],\[0,0\]\]

**Output:** \[3,1\]

**Explanation:**

- For `queries[0] = [0, 1]`, the subarray is `[nums[0], nums[1]] = [2, 2]`.

  - The stable subarrays are `[2]`, `[2]`, and `[2, 2]`. The total number of stable subarrays is 3.
- For `queries[1] = [0, 0]`, the subarray is `[nums[0]] = [2]`.

  - The stable subarray is `[2]`. The total number of stable subarrays is 1.

Thus, `ans = [3, 1]`.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= queries.length <= 105`
- `queries[i] = [li, ri]`
- `0 <= li <= ri <= nums.length - 1`

## Hints

- Identify maximal non-decreasing segments. Each segment of length `L` contributes `L * (L + 1) / 2` stable subarrays.
- Build a prefix array of total stable subarrays ending at each index.
- For query `[l, r]`, compute the prefix sum in the range and adjust for the left segment crossing `l`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countStableSubarrays(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> countStableSubarrays(vector<int>& nums, vector<vector<int>>& queries) {
        
    }
};
```
