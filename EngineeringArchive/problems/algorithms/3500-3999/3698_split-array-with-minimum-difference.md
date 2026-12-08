---
id: "3698"
slug: "split-array-with-minimum-difference"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","prefix-sum"]
ac_rate: 29.701952723535456
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/split-array-with-minimum-difference/"
leetcode_com_url: "https://leetcode.com/problems/split-array-with-minimum-difference/"
---

# 3698. 分割数组得到最小绝对差 / Split Array With Minimum Difference

## 中文题目

给你一个整数数组 `nums`。

将数组 **恰好** 分成两个子数组 `left` 和 `right` ，使得 `left` **严格递增** ，`right` **严格递减** 。

返回 `left` 与 `right` 的元素和之间 **绝对差值的最小可能值** 。如果不存在有效的分割方案，则返回 `-1` 。

**子数组** 是数组中连续的非空元素序列。

当数组中每个元素都严格大于其前一个元素（如果存在）时，称该数组为严格递增。

当数组中每个元素都严格小于其前一个元素（如果存在）时，称该数组为严格递减。

**示例 1：**

**输入：** nums = \[1,3,2\]

**输出：** 2

**解释：**

| `i` | `left` | `right` | 是否有效 | `left` 和 | `right` 和 | 绝对差值 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | \[1\] | \[3, 2\] | 是 | 1 | 5 | `\|1 - 5\| = 4` |
| 1 | \[1, 3\] | \[2\] | 是 | 4 | 2 | `\|4 - 2\| = 2` |

因此，最小绝对差值为 2。

**示例 2：**

**输入：** nums = \[1,2,4,3\]

**输出：** 4

**解释：**

| `i` | `left` | `right` | 是否有效 | `left` 和 | `right` 和 | 绝对差值 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | \[1\] | \[2, 4, 3\] | 否 | 1 | 9 | - |
| 1 | \[1, 2\] | \[4, 3\] | 是 | 3 | 7 | `\|3 - 7\| = 4` |
| 2 | \[1, 2, 4\] | \[3\] | 是 | 7 | 3 | `\|7 - 3\| = 4` |

因此，最小绝对差值为 4。

**示例 3：**

**输入：** nums = \[3,1,2\]

**输出：** -1

**解释：**

不存在有效的分割方案，因此答案为 -1。

**提示：**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

Split the array into **exactly** two subarrays, `left` and `right`, such that `left` is **strictly increasing**  and `right` is **strictly decreasing**.

Return the **minimum possible absolute difference** between the sums of `left` and `right`. If no valid split exists, return `-1`.

**Example 1:**

**Input:** nums = \[1,3,2\]

**Output:** 2

**Explanation:**

| `i` | `left` | `right` | Validity | `left` sum | `right` sum | Absolute difference |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | \[1\] | \[3, 2\] | Yes | 1 | 5 | `\|1 - 5\| = 4` |
| 1 | \[1, 3\] | \[2\] | Yes | 4 | 2 | `\|4 - 2\| = 2` |

Thus, the minimum absolute difference is 2.

**Example 2:**

**Input:** nums = \[1,2,4,3\]

**Output:** 4

**Explanation:**

| `i` | `left` | `right` | Validity | `left` sum | `right` sum | Absolute difference |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | \[1\] | \[2, 4, 3\] | No | 1 | 9 | - |
| 1 | \[1, 2\] | \[4, 3\] | Yes | 3 | 7 | `\|3 - 7\| = 4` |
| 2 | \[1, 2, 4\] | \[3\] | Yes | 7 | 3 | `\|7 - 3\| = 4` |

Thus, the minimum absolute difference is 4.

**Example 3:**

**Input:** nums = \[3,1,2\]

**Output:** -1

**Explanation:**

No valid split exists, so the answer is -1.

**Constraints:**

- `2 <= nums.length <= 105`
- `1 <= nums[i] <= 105`

## Hints

- Build a prefix boolean `inc[i]` that is true iff the subarray `nums[0..i]` is strictly increasing.
- Build a suffix boolean `dec[i]` that is true iff the subarray `nums[i..n - 1]` is strictly decreasing.
- A split after index `i` (where `0 <= i < n - 1`) is valid iff `inc[i] && dec[i + 1]`.
- Build a prefix-sum array `pref`, and use it to check if a valid split exists. If no valid split exists return `-1`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def splitArray(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long splitArray(vector<int>& nums) {
        
    }
};
```
