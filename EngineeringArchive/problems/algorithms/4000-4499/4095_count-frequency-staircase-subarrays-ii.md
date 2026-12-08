---
id: "4095"
slug: "count-frequency-staircase-subarrays-ii"
difficulty: "Hard"
category: "Algorithms"
tags: []
ac_rate: 34.343434343434346
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-frequency-staircase-subarrays-ii/"
leetcode_com_url: "https://leetcode.com/problems/count-frequency-staircase-subarrays-ii/"
---

# 4095. 统计频次阶梯子数组的数目 II / Count Frequency Staircase Subarrays II

## 中文题目

给你一个整数数组 `nums`。

考虑一个**子数组**中的所有**不同值**，并按它们首次出现的顺序排列。

如果其中有 `k` 个不同值，且第一个不同值**恰好出现一次**，第二个不同值**恰好出现两次**，以此类推，第 `k` 个不同值**恰好**出现 `k` 次，则称该子数组为**频次阶梯**。

即，按首次出现的顺序排列的各个不同值，其出现次数必须恰好为 `1, 2, 3, ..., k`。

返回 `nums` 中频次阶梯子数组的**数量**。

**子数组**是数组中一段连续且**非空**的元素序列。

一个值在子数组中的**频次**，是指它在该子数组中出现的次数。

**示例 1：**

**输入：** nums = \[5,8,8,2,2,2\]

**输出：** 9

**解释：**

每个单元素子数组的频次序列都是 `[1]`，这样的子数组共有 6 个。另外还有 3 个更长的子数组符合条件：

| 子数组 | 按首次出现顺序排列的值 | 频次 |
| --- | --- | --- |
| `nums[0...2] = [5, 8, 8]` | 先 5，后 8 | \[1, 2\] |
| `nums[2...4] = [8, 2, 2]` | 先 8，后 2 | \[1, 2\] |
| `nums[0...5] = [5, 8, 8, 2, 2, 2]` | 依次为 5、8、2 | \[1, 2, 3\] |

因此，答案为 `6 + 3 = 9`。

**示例 2：**

**输入：** nums = \[6,6,9,9\]

**输出：** 5

**解释：**

每个单元素子数组的频次序列都是 `[1]`，这样的子数组共有 4 个。另外还有 1 个更长的子数组符合条件：

| 子数组 | 按首次出现顺序排列的值 | 频次 |
| --- | --- | --- |
| `nums[1...3] = [6, 9, 9]` | 先 6，后 9 | \[1, 2\] |

因此，答案为 `4 + 1 = 5`。

**示例 3：**

**输入：** nums = \[2,3,4,4,3,4\]

**输出：** 8

**解释：**

每个单元素子数组的频次序列都是 `[1]`，这样的子数组共有 6 个。另外还有 2 个更长的子数组符合条件：

| 子数组 | 按首次出现顺序排列的值 | 频次 |
| --- | --- | --- |
| `nums[1...3] = [3, 4, 4]` | 先 3，后 4 | \[1, 2\] |
| `nums[0...5] = [2, 3, 4, 4, 3, 4]` | 依次为 2、3、4 | \[1, 2, 3\] |

因此，答案为 `6 + 2 = 8`。

**提示：**

- `1 <= nums.length <= 5 * 104`
- `1 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

Consider the **distinct** values of a **subarray** in the order in which they first appear.

If there are `k` distinct values, the subarray is called a **frequency staircase** if the first distinct value occurs **exactly once**, the second distinct value occurs **exactly twice**, and so on, with the `kth` distinct value occurring **exactly** `k` times.

Equivalently, the frequencies of the distinct values, in the order of their first occurrence, must be exactly `1, 2, 3, ..., k`.

Return the **number** of frequency staircase subarrays in `nums`.

**Example 1:**

**Input:** nums = \[5,8,8,2,2,2\]

**Output:** 9

**Explanation:**

Every single-element subarray has frequencies `[1]`, and there are 6 of them. 3 longer subarrays also qualify:

| Subarray | Values by first appearance | Frequencies |
| --- | --- | --- |
| `nums[0...2] = [5, 8, 8]` | 5, then 8 | \[1, 2\] |
| `nums[2...4] = [8, 2, 2]` | 8, then 2 | \[1, 2\] |
| `nums[0...5] = [5, 8, 8, 2, 2, 2]` | 5, then 8, then 2 | \[1, 2, 3\] |

So the answer is `6 + 3 = 9`.

**Example 2:**

**Input:** nums = \[6,6,9,9\]

**Output:** 5

**Explanation:**

Every single-element subarray has frequencies `[1]`, and there are 4 of them. 1 longer subarray also qualifies:

| Subarray | Values by first appearance | Frequencies |
| --- | --- | --- |
| `nums[1...3] = [6, 9, 9]` | 6, then 9 | \[1, 2\] |

So the answer is `4 + 1 = 5`.

**Example 3:**

**Input:** nums = \[2,3,4,4,3,4\]

**Output:** 8

**Explanation:**

Every single-element subarray has frequencies `[1]`, and there are 6 of them. 2 longer subarrays also qualify:

| Subarray | Values by first appearance | Frequencies |
| --- | --- | --- |
| `nums[1...3] = [3, 4, 4]` | 3, then 4 | \[1, 2\] |
| `nums[0...5] = [2, 3, 4, 4, 3, 4]` | 2, then 3, then 4 | \[1, 2, 3\] |

So the answer is `6 + 2 = 8`.

**Constraints:**

- `1 <= nums.length <= 5 * 104`
- `1 <= nums[i] <= 105`

## Hints

- A staircase with `k` distinct values has length `k * (k + 1) / 2`. Therefore, its distinct-value count cannot exceed the largest `K` satisfying `K * (K + 1) / 2 <= nums.length`.
- Fix the left endpoint and extend the right endpoint, maintaining each value's first-appearance rank, frequency, and the number of frequency mismatches.
- Stop extending when a frequency exceeds its assigned rank or the number of distinct values exceeds `K`..
- Before either cutoff, the first value occurs exactly once and there are at most `K` distinct values. For each right endpoint, this allows at most `K` candidate left endpoints, giving `O(n * K)` total time

## Similar Questions

- [统计频次阶梯子数组的数目 I](https://leetcode.cn/problems/count-frequency-staircase-subarrays-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countStaircase(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countStaircase(vector<int>& nums) {
        
    }
};
```
