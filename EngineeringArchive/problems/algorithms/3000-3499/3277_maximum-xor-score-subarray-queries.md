---
id: "3277"
slug: "maximum-xor-score-subarray-queries"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 49.09186628060016
likes: 17
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-xor-score-subarray-queries/"
leetcode_com_url: "https://leetcode.com/problems/maximum-xor-score-subarray-queries/"
---

# 3277. 查询子数组最大异或分数 / Maximum XOR Score Subarray Queries

## 中文题目

给你一个由 `n` 个整数组成的数组 `nums`，以及一个大小为 `q` 的二维整数数组 `queries`，其中 `queries[i] = [li, ri]`。

对于每一个查询，你需要找出 `nums[li..ri]` 中任意 子数组 的 **最大异或分数**。

**数组的异或分数** 需要对数组 `a` 反复执行以下操作，直到只剩一个元素，剩下的那个元素就是 **异或分数**：

- 对于除最后一个下标以外的所有下标 `i`，同时将 `a[i]` 替换为 `a[i] XOR a[i + 1]` 。
- 移除数组的最后一个元素。

返回一个大小为 `q` 的数组 `answer`，其中 `answer[i]` 表示查询 `i` 的答案。

**示例 1：**

**输入：** nums = \[2,8,4,32,16,1\], queries = \[\[0,2\],\[1,4\],\[0,5\]\]

**输出：** \[12,60,60\]

**解释：**

在第一个查询中，`nums[0..2]` 的子数组分别是 `[2]`, `[8]`, `[4]`, `[2, 8]`, `[8, 4]`, 和 `[2, 8, 4]`，它们的异或分数分别为 2, 8, 4, 10, 12, 和 6。查询的答案是 12，所有异或分数中的最大值。

在第二个查询中，`nums[1..4]` 的子数组中最大的异或分数是子数组 `nums[1..4]` 的异或分数，为 60。

在第三个查询中，`nums[0..5]` 的子数组中最大的异或分数是子数组 `nums[1..4]` 的异或分数，为 60。

**示例 2：**

**输入：** nums = \[0,7,3,2,8,5,1\], queries = \[\[0,3\],\[1,5\],\[2,4\],\[2,6\],\[5,6\]\]

**输出：** \[7,14,11,14,5\]

**解释：**

| 下标 | nums\[l<sub>i</sub>..r<sub>i</sub>\] | 最大异或分数子数组 | 子数组最大异或分数 |
| --- | --- | --- | --- |
| 0 | \[0, 7, 3, 2\] | \[7\] | 7 |
| 1 | \[7, 3, 2, 8, 5\] | \[7, 3, 2, 8\] | 14 |
| 2 | \[3, 2, 8\] | \[3, 2, 8\] | 11 |
| 3 | \[3, 2, 8, 5, 1\] | \[2, 8, 5, 1\] | 14 |
| 4 | \[5, 1\] | \[5\] | 5 |

**提示：**

- `1 <= n == nums.length <= 2000`
- `0 <= nums[i] <= 231 - 1`
- `1 <= q == queries.length <= 105`
- `queries[i].length == 2`
- `queries[i] = [li, ri]`
- `0 <= li <= ri <= n - 1`

## English Statement

You are given an array `nums` of `n` integers, and a 2D integer array `queries` of size `q`, where `queries[i] = [li, ri]`.

For each query, you must find the **maximum XOR score** of any subarray of `nums[li..ri]`.

The **XOR score** of an array `a` is found by repeatedly applying the following operations on `a` so that only one element remains, that is the **score**:

- Simultaneously replace `a[i]` with `a[i] XOR a[i + 1]` for all indices `i` except the last one.
- Remove the last element of `a`.

Return an array `answer` of size `q` where `answer[i]` is the answer to query `i`.

**Example 1:**

**Input:** nums = \[2,8,4,32,16,1\], queries = \[\[0,2\],\[1,4\],\[0,5\]\]

**Output:** \[12,60,60\]

**Explanation:**

In the first query, `nums[0..2]` has 6 subarrays `[2]`, `[8]`, `[4]`, `[2, 8]`, `[8, 4]`, and `[2, 8, 4]` each with a respective XOR score of 2, 8, 4, 10, 12, and 6. The answer for the query is 12, the largest of all XOR scores.

In the second query, the subarray of `nums[1..4]` with the largest XOR score is `nums[1..4]` with a score of 60.

In the third query, the subarray of `nums[0..5]` with the largest XOR score is `nums[1..4]` with a score of 60.

**Example 2:**

**Input:** nums = \[0,7,3,2,8,5,1\], queries = \[\[0,3\],\[1,5\],\[2,4\],\[2,6\],\[5,6\]\]

**Output:** \[7,14,11,14,5\]

**Explanation:**

| Index | nums\[l<sub>i</sub>..r<sub>i</sub>\] | Maximum XOR Score Subarray | Maximum Subarray XOR Score |
| --- | --- | --- | --- |
| 0 | \[0, 7, 3, 2\] | \[7\] | 7 |
| 1 | \[7, 3, 2, 8, 5\] | \[7, 3, 2, 8\] | 14 |
| 2 | \[3, 2, 8\] | \[3, 2, 8\] | 11 |
| 3 | \[3, 2, 8, 5, 1\] | \[2, 8, 5, 1\] | 14 |
| 4 | \[5, 1\] | \[5\] | 5 |

**Constraints:**

- `1 <= n == nums.length <= 2000`
- `0 <= nums[i] <= 231 - 1`
- `1 <= q == queries.length <= 105`
- ` queries[i].length == 2  `
- `queries[i] = [li, ri]`
- `0 <= li <= ri <= n - 1`

## Hints

- Precompute the XOR score of every subarray.
- Try to find a relationship between XOR score of `nums[i..j], nums[i..j + 1], nums[i..j + 2], …`. Do you notice any pattern?
- If `dp[i][j]` is the XOR score of subarray `nums[i..j]`, `dp[i][j] = dp[i - 1][j] XOR dp[i - 1][j + 1]`.

## Similar Questions

- [使所有区间的异或结果为零](https://leetcode.cn/problems/make-the-xor-of-all-segments-equal-to-zero/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maximumSubarrayXor(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> maximumSubarrayXor(vector<int>& nums, vector<vector<int>>& queries) {
        
    }
};
```
