---
id: "4054"
slug: "count-shadow-pairs-i"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 52.97914597815293
likes: 4
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-shadow-pairs-i/"
leetcode_com_url: "https://leetcode.com/problems/count-shadow-pairs-i/"
---

# 4054. 统计影子数对 I / Count Shadow Pairs I

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。

如果一对下标 `(i, j)` 满足以下所有条件，则称其为一个**影子对** ：

- `0 <= i < j < n`
- `nums[i] < nums[j]`
- **不存在** 下标 `k`，使得 `i < k < j` 且 `nums[k] < nums[i] < nums[j]`。

返回 **影子对** 的总数。

**示例 1：**

**输入：** nums = \[3,1,4,1,5\]

**输出：** 3

**解释：**

| `(i, j)` | `nums[i]` | `nums[j]` | 为何是影子对 |
| --- | --- | --- | --- |
| (1, 2) | 1 | 4 | 不存在满足 `1 < k < 2` 的下标 `k` |
| (1, 4) | 1 | 5 | `nums[2] = 4` 和 `nums[3] = 1` 都不小于 1 |
| (3, 4) | 1 | 5 | 不存在满足 `3 < k < 4` 的下标 `k` |

因此，答案为 3。

**示例 2：**

**输入：** nums = \[6,7,6,6,7\]

**输出：** 4

**解释：**

| `(i, j)` | `nums[i]` | `nums[j]` | 为何是影子对 |
| --- | --- | --- | --- |
| (0, 1) | 6 | 7 | 不存在满足 `0 < k < 1` 的下标 `k` |
| (0, 4) | 6 | 7 | `nums[1] = 7`、`nums[2] = 6` 和 `nums[3] = 6` 都不小于 6 |
| (2, 4) | 6 | 7 | `nums[3] = 6` 不小于 6 |
| (3, 4) | 6 | 7 | 不存在满足 `3 < k < 4` 的下标 `k` |

因此，答案为 4。

**示例 3：**

**输入：** nums = \[1,2,3,4\]

**输出：** 6

**解释：**

| `(i, j)` | `nums[i]` | `nums[j]` | 为何是影子对 |
| --- | --- | --- | --- |
| (0, 1) | 1 | 2 | 不存在满足 `0 < k < 1` 的下标 `k` |
| (0, 2) | 1 | 3 | `nums[1] = 2` 不小于 1 |
| (0, 3) | 1 | 4 | `nums[1] = 2` 和 `nums[2] = 3` 都不小于 1 |
| (1, 2) | 2 | 3 | 不存在满足 `1 < k < 2` 的下标 `k` |
| (1, 3) | 2 | 4 | `nums[2] = 3` 不小于 2 |
| (2, 3) | 3 | 4 | 不存在满足 `2 < k < 3` 的下标 `k` |

因此，答案为 6。

**提示：**

- `3 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums` of length `n`.

A pair of indices `(i, j)` is called a **shadow pair** if all of the following conditions are satisfied:

- `0 <= i < j < n`
- `nums[i] < nums[j]`
- There **does not exist** an index `k` such that `i < k < j` and `nums[k] < nums[i] < nums[j]`.

Return the total number of **shadow pairs**.

**Example 1:**

**Input:** nums = \[3,1,4,1,5\]

**Output:** 3

**Explanation:**

| `(i, j)` | `nums[i]` | `nums[j]` | Shadow Pair |
| --- | --- | --- | --- |
| (1, 2) | 1 | 4 | No index `k` exists such that `1 < k < 2` |
| (1, 4) | 1 | 5 | `nums[2] = 4` and `nums[3] = 1` are not smaller than 1 |
| (3, 4) | 1 | 5 | No index `k` exists such that `3 < k < 4` |

Thus, the answer is 3.

**Example 2:**

**Input:** nums = \[6,7,6,6,7\]

**Output:** 4

**Explanation:**

| `(i, j)` | `nums[i]` | `nums[j]` | Shadow Pair |
| --- | --- | --- | --- |
| (0, 1) | 6 | 7 | No index `k` exists such that `0 < k < 1` |
| (0, 4) | 6 | 7 | `nums[1] = 7`, `nums[2] = 6`, and `nums[3] = 6` are not smaller than 6 |
| (2, 4) | 6 | 7 | `nums[3] = 6` is not smaller than 6 |
| (3, 4) | 6 | 7 | No index `k` exists such that `3 < k < 4` |

Thus, the answer is 4.

**Example 3:**

**Input:** nums = \[1,2,3,4\]

**Output:** 6

**Explanation:**

| `(i, j)` | `nums[i]` | `nums[j]` | Shadow Pair |
| --- | --- | --- | --- |
| (0, 1) | 1 | 2 | No index `k` exists such that `0 < k < 1` |
| (0, 2) | 1 | 3 | `nums[1] = 2` is not smaller than 1 |
| (0, 3) | 1 | 4 | `nums[1] = 2` and `nums[2] = 3` are not smaller than 1 |
| (1, 2) | 2 | 3 | No index `k` exists such that `1 < k < 2` |
| (1, 3) | 2 | 4 | `nums[2] = 3` is not smaller than 2 |
| (2, 3) | 3 | 4 | No index `k` exists such that `2 < k < 3` |

Thus, the answer is 6.

**Constraints:**

- `3 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- **1a (Monotonic Stack).** Process elements from left to right. When the current value is `x`, any earlier candidate with a value greater than `x` can never form a shadow pair with a later element. Remove these candidates using a non-decreasing stack.
- **1b (Monotonic Stack).** Among the remaining candidates, every value strictly smaller than `x` forms a shadow pair with the current index. Group equal values and maintain the total number of candidates so that each contribution can be calculated without scanning the stack.
- **2a (Monotonic Stack + Fenwick Tree).** For each index `i`, find the first index `r[i]` to its right with a strictly smaller value, or use `n` if none exists. Count indices `j` satisfying `i < j < r[i]` and `nums[j] > nums[i]`.
- **2b (Monotonic Stack + Fenwick Tree).** Process elements in decreasing order of value, storing their indices in a Fenwick tree. Query the required index interval before inserting the current group of equal values.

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
    long long shadowPairs(vector<int>& nums) {
        
    }
};
```
