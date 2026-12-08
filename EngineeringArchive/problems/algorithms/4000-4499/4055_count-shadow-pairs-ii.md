---
id: "4055"
slug: "count-shadow-pairs-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","binary-indexed-tree","segment-tree","array","binary-search","divide-and-conquer","sorting","monotonic-stack"]
ac_rate: 54.05819295558959
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-shadow-pairs-ii/"
leetcode_com_url: "https://leetcode.com/problems/count-shadow-pairs-ii/"
---

# 4055. 统计影子数对 II / Count Shadow Pairs II

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

如果一对下标 `(i, j)` 满足以下所有条件，则称其为一个**影子对**：

- `0 <= i < j < n`
- `nums[i] < nums[j]`
- **不存在**下标 `k`，使得 `i < k < j` 且 `nums[i] < nums[k] < nums[j]`。

返回**影子对**的总数。

**示例 1：**

**输入：** nums = \[3,1,4,2,5\]

**输出：** 5

**解释：**

| `(i, j)` | `nums[i]` | `nums[j]` | 为何是影子对 |
| --- | --- | --- | --- |
| (0, 2) | 3 | 4 | `nums[1] = 1` 不严格位于 3 和 4 之间 |
| (1, 2) | 1 | 4 | 不存在满足 `1 < k < 2` 的下标 `k` |
| (1, 3) | 1 | 2 | `nums[2] = 4` 不严格位于 1 和 2 之间 |
| (2, 4) | 4 | 5 | `nums[3] = 2` 不严格位于 4 和 5 之间 |
| (3, 4) | 2 | 5 | 不存在满足 `3 < k < 4` 的下标 `k` |

因此，答案为 5。

**示例 2：**

**输入：** nums = \[6,7,8,9\]

**输出：** 3

**解释：**

| `(i, j)` | `nums[i]` | `nums[j]` | 为何是影子对 |
| --- | --- | --- | --- |
| (0, 1) | 6 | 7 | 不存在满足 `0 < k < 1` 的下标 `k` |
| (1, 2) | 7 | 8 | 不存在满足 `1 < k < 2` 的下标 `k` |
| (2, 3) | 8 | 9 | 不存在满足 `2 < k < 3` 的下标 `k` |

因此，答案为 3。

**提示：**

- `3 <= n == nums.length <= 5 * 104`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums` of length `n`.

A pair of indices `(i, j)` is called a **shadow pair** if all of the following conditions are satisfied:

- `0 <= i < j < n`
- `nums[i] < nums[j]`
- There **does not exist** an index `k` such that `i < k < j` and `nums[i] < nums[k] < nums[j]`.

Return the total number of **shadow pairs**.

**Example 1:**

**Input:** nums = \[3,1,4,2,5\]

**Output:** 5

**Explanation:**

| `(i, j)` | `nums[i]` | `nums[j]` | Shadow Pair |
| --- | --- | --- | --- |
| (0, 2) | 3 | 4 | `nums[1] = 1` is not strictly between 3 and 4 |
| (1, 2) | 1 | 4 | No index `k` exists such that `1 < k < 2` |
| (1, 3) | 1 | 2 | `nums[2] = 4` is not strictly between 1 and 2 |
| (2, 4) | 4 | 5 | `nums[3] = 2` is not strictly between 4 and 5 |
| (3, 4) | 2 | 5 | No index `k` exists such that `3 < k < 4` |

Thus, the answer is 5.

**Example 2:**

**Input:** nums = \[6,7,8,9\]

**Output:** 3

**Explanation:**

| `(i, j)` | `nums[i]` | `nums[j]` | Shadow Pair |
| --- | --- | --- | --- |
| (0, 1) | 6 | 7 | No index `k` exists such that `0 < k < 1` |
| (1, 2) | 7 | 8 | No index `k` exists such that `1 < k < 2` |
| (2, 3) | 8 | 9 | No index `k` exists such that `2 < k < 3` |

Thus, the answer is 3.

**Constraints:**

- `3 <= n == nums.length <= 5 * 104`
- `1 <= nums[i] <= 109`

## Hints

- Divide the array into two halves. Recursively count pairs within each half, then count pairs whose endpoints lie in different halves.
- For each left endpoint `i`, let `b[i]` be the smallest value greater than `nums[i]` appearing after `i` in the left half, or positive infinity if none exists. For each right endpoint `j`, let `c[j]` be the largest value smaller than `nums[j]` appearing before `j` in the right half, or negative infinity if none exists. Compute these bounds using ordered sets.
- A pair crossing the split is valid exactly when `c[j] <= nums[i] < nums[j] <= b[i]`.
- Process right endpoints in increasing order of `nums[j]`. Use a Fenwick tree over compressed values to maintain left endpoints satisfying `nums[i] < nums[j] <= b[i]`, then count those with `nums[i] >= c[j]`. This gives an overall `O(n log2 n)` solution.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def shadowPairs(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int shadowPairs(vector<int>& nums) {
        
    }
};
```
