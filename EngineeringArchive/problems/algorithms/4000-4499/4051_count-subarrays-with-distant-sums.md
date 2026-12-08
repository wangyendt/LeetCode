---
id: "4051"
slug: "count-subarrays-with-distant-sums"
difficulty: "Hard"
category: "Algorithms"
tags: ["binary-indexed-tree","segment-tree","array","binary-search","prefix-sum"]
ac_rate: 50.71521456436931
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-subarrays-with-distant-sums/"
leetcode_com_url: "https://leetcode.com/problems/count-subarrays-with-distant-sums/"
---

# 4051. 统计遥远子数组的数目 / Count Subarrays with Distant Sums

## 中文题目

给你一个整数数组 `nums` ，以及两个整数 `goal` 和 `k` 。

如果一个 **子数组** `nums[i..j]` 满足其元素和与 `goal` 之间的 **绝对差****至少** 为 `k` ，则称其为 **遥远的** 。

返回 **遥远的** 子数组的数量。

**子数组** 是数组中连续的**非空**元素序列。

**示例 1：**

**输入：** nums = \[1,2,1\], goal = 4, k = 1

**输出：** 5

**解释：**

对于 `k = 1` ，遥远的子数组为：

| `i` | `j` | `nums[i..j]` | 元素和 | `abs(sum - goal)` |
| --- | --- | --- | --- | --- |
| 0 | 0 | `[1]` | 1 | 3 |
| 1 | 1 | `[2]` | 2 | 2 |
| 2 | 2 | `[1]` | 1 | 3 |
| 0 | 1 | `[1, 2]` | 3 | 1 |
| 1 | 2 | `[2, 1]` | 3 | 1 |

因此，答案为 5。

**示例 2：**

**输入：** nums = \[2,-1,3\], goal = 2, k = 2

**输出：** 2

**解释：**

对于 `k = 2` ，遥远的子数组为：

| `i` | `j` | `nums[i..j]` | 元素和 | `abs(sum - goal)` |
| --- | --- | --- | --- | --- |
| 1 | 1 | `[-1]` | -1 | 3 |
| 0 | 2 | `[2, -1, 3]` | 4 | 2 |

因此，答案为 2。

**示例 3：**

**输入：** nums = \[-3,1,2\], goal = 0, k = 3

**输出：** 2

**解释：**

对于 `k = 3` ，遥远的子数组为：

| `i` | `j` | `nums[i..j]` | 元素和 | `abs(sum - goal)` |
| --- | --- | --- | --- | --- |
| 0 | 0 | `[-3]` | -3 | 3 |
| 1 | 2 | `[1, 2]` | 3 | 3 |

因此，答案为 2。

**提示：**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`
- `-109 <= goal <= 109`
- `0 <= k <= 109`

## English Statement

You are given an integer array `nums` and two integers `goal` and `k`.

A subarray `nums[i..j]` is considered **distant** if the **absolute difference** between its sum and `goal` is **at least** `k`.

Return the number of **distant** subarrays.

**Example 1:**

**Input:** nums = \[1,2,1\], goal = 4, k = 1

**Output:** 5

**Explanation:**

The distant subarrays for `k = 1` are:

| `i` | `j` | `nums[i..j]` | Sum | `abs(sum - goal)` |
| --- | --- | --- | --- | --- |
| 0 | 0 | `[1]` | 1 | 3 |
| 1 | 1 | `[2]` | 2 | 2 |
| 2 | 2 | `[1]` | 1 | 3 |
| 0 | 1 | `[1, 2]` | 3 | 1 |
| 1 | 2 | `[2, 1]` | 3 | 1 |

Thus, the answer is 5.

**Example 2:**

**Input:** nums = \[2,-1,3\], goal = 2, k = 2

**Output:** 2

**Explanation:**

The distant subarrays for `k = 2` are:

| `i` | `j` | `nums[i..j]` | Sum | `abs(sum - goal)` |
| --- | --- | --- | --- | --- |
| 1 | 1 | `[-1]` | -1 | 3 |
| 0 | 2 | `[2, -1, 3]` | 4 | 2 |

Thus, the answer is 2.

**Example 3:**

**Input:** nums = \[-3,1,2\], goal = 0, k = 3

**Output:** 2

**Explanation:**

The distant subarrays for `k = 3` are:

| `i` | `j` | `nums[i..j]` | Sum | `abs(sum - goal)` |
| --- | --- | --- | --- | --- |
| 0 | 0 | `[-3]` | -3 | 3 |
| 1 | 2 | `[1, 2]` | 3 | 3 |

Thus, the answer is 2.

**Constraints:**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`
- `-109 <= goal <= 109`
- `0 <= k <= 109`

## Hints

- **1a (Fenwick Tree).** If `k = 0`, every subarray is distant. Otherwise, for a current prefix sum `s` and an earlier prefix sum `p`, the subarray is distant when `p <= s - goal - k` or `p >= s - goal + k`.
- **1b (Fenwick Tree).** Compress the prefix sums and process them from left to right. Use a Fenwick tree to count earlier prefix sums in these two ranges, querying before inserting the current prefix sum.
- **2a (Merge Sort).** Count the complementary subarrays whose sums satisfy `goal - k < sum < goal + k`, then subtract this count from `n * (n + 1) / 2`. Handle `k = 0` directly.
- **2b (Merge Sort).** Apply merge sort to the prefix sums. At each merge, use two pointers across the sorted halves to count differences strictly between the two bounds.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def distantSubarrays(self, nums: list[int], goal: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long distantSubarrays(vector<int>& nums, int goal, int k) {
        
    }
};
```
