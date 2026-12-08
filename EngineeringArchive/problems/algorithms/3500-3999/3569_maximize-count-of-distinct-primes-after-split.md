---
id: "3569"
slug: "maximize-count-of-distinct-primes-after-split"
difficulty: "Hard"
category: "Algorithms"
tags: ["segment-tree","array","hash-table","math","number-theory","ordered-set"]
ac_rate: 46.63250366032211
likes: 5
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximize-count-of-distinct-primes-after-split/"
leetcode_com_url: "https://leetcode.com/problems/maximize-count-of-distinct-primes-after-split/"
---

# 3569. 分割数组后不同质数的最大数目 / Maximize Count of Distinct Primes After Split

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`，以及一个二维整数数组 `queries`，其中 `queries[i] = [idx, val]`。

对于每个查询：

1. 更新 `nums[idx] = val`。
2. 选择一个满足 `1 <= k < n` 的整数 `k` ，将数组分为非空前缀 `nums[0..k-1]` 和后缀 `nums[k..n-1]`，使得每部分中 **不同** 质数的数量之和 **最大** 。

**注意：**每次查询对数组的更改将持续到后续的查询中。

返回一个数组，包含每个查询的结果，按给定的顺序排列。

质数是大于 1 的自然数，只有 1 和它本身两个因数。

**示例 1：**

**输入:** nums = \[2,1,3,1,2\], queries = \[\[1,2\],\[3,3\]\]

**输出:** \[3,4\]

**解释:**

- 初始时 `nums = [2, 1, 3, 1, 2]`。
- 在第一次查询后，`nums = [2, 2, 3, 1, 2]`。将 `nums` 分为 `[2]` 和 `[2, 3, 1, 2]`。`[2]` 包含 1 个不同的质数，`[2, 3, 1, 2]` 包含 2 个不同的质数。所以此查询的答案是 `1 + 2 = 3`。
- 在第二次查询后，`nums = [2, 2, 3, 3, 2]`。将 `nums` 分为 `[2, 2, 3]` 和 `[3, 2]`，其答案为 `2 + 2 = 4`。
- 最终输出为 `[3, 4]`。

**示例 2：**

**输入:** nums = \[2,1,4\], queries = \[\[0,1\]\]

**输出:** \[0\]

**解释:**

- 初始时 `nums = [2, 1, 4]`。
- 在第一次查询后，`nums = [1, 1, 4]`。此时数组中没有质数，因此此查询的答案为 0。
- 最终输出为 `[0]`。

**提示：**

- `2 <= n == nums.length <= 5 * 104`
- `1 <= queries.length <= 5 * 104`
- `1 <= nums[i] <= 105`
- `0 <= queries[i][0] < nums.length`
- `1 <= queries[i][1] <= 105`

## English Statement

You are given an integer array `nums` having length `n` and a 2D integer array `queries` where `queries[i] = [idx, val]`.

For each query:

1. Update `nums[idx] = val`.
2. Choose an integer `k` with `1 <= k < n` to split the array into the non-empty prefix `nums[0..k-1]` and suffix `nums[k..n-1]` such that the sum of the counts of **distinct** prime values in each part is **maximum**.

**Note:** The changes made to the array in one query persist into the next query.

Return an array containing the result for each query, in the order they are given.

**Example 1:**

**Input:** nums = \[2,1,3,1,2\], queries = \[\[1,2\],\[3,3\]\]

**Output:** \[3,4\]

**Explanation:**

- Initially `nums = [2, 1, 3, 1, 2]`.
- After 1<sup>st</sup> query, `nums = [2, 2, 3, 1, 2]`. Split `nums` into `[2]` and `[2, 3, 1, 2]`. `[2]` consists of 1 distinct prime and `[2, 3, 1, 2]` consists of 2 distinct primes. Hence, the answer for this query is `1 + 2 = 3`.
- After 2<sup>nd</sup> query, `nums = [2, 2, 3, 3, 2]`. Split `nums` into `[2, 2, 3]` and `[3, 2]` with an answer of `2 + 2 = 4`.
- The output is `[3, 4]`.

**Example 2:**

**Input:** nums = \[2,1,4\], queries = \[\[0,1\]\]

**Output:** \[0\]

**Explanation:**

- Initially `nums = [2, 1, 4]`.
- After 1<sup>st</sup> query, `nums = [1, 1, 4]`. There are no prime numbers in `nums`, hence the answer for this query is 0.
- The output is `[0]`.

**Constraints:**

- `2 <= n == nums.length <= 5 * 104`
- `1 <= queries.length <= 5 * 104`
- `1 <= nums[i] <= 105`
- `0 <= queries[i][0] < nums.length`
- `1 <= queries[i][1] <= 105`

## Hints

- Preprocess all primes up to `max(nums)` with a sieve to enable O(1) primality checks.
- For each prime `p`, record its occurrence `indices`; if it appears at least twice, treat `[first, last]` as a segment, and note that the split position `k` with the most overlapping segments equals the number of primes counted on both sides.
- Use a segment tree with lazy propagation over all possible `k` to maintain, update, and query the sum of distinct-prime counts in the prefix and suffix, adjusting for overlaps.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumCount(self, nums: List[int], queries: List[List[int]]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> maximumCount(vector<int>& nums, vector<vector<int>>& queries) {
        
    }
};
```
