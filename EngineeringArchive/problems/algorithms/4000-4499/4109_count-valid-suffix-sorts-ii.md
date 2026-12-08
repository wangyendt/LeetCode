---
id: "4109"
slug: "count-valid-suffix-sorts-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","counting","string-matching","sliding-window","hash-function","rolling-hash"]
ac_rate: 52.50596658711217
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-valid-suffix-sorts-ii/"
leetcode_com_url: "https://leetcode.com/problems/count-valid-suffix-sorts-ii/"
---

# 4109. 统计有效后缀排序的数量 II / Count Valid Suffix Sorts II

## 中文题目

给你两个整数数组 `nums` 和 `target`，长度分别为 `n` 和 `m`，其中 `n <= m`。

对于每个下标 `i`，考虑将原数组的 **后缀** `nums[i..n - 1]` 按 **非递增顺序** 排序。

返回一个长度为 `m - n + 1` 的整数数组 `ans`，其中 `ans[k]` 表示使排序后的数组等于 `target[k..k + n - 1]` 的下标 `i` 的数量。

数组的 **后缀** 是从任意下标开始并延伸至数组末尾的子数组。

**示例 1：**

**输入：** nums = \[2,2,3\], target = \[2,2,3,2,1,3,2,2\]

**输出：** \[1,1,0,0,0,1\]

**解释：**

分别对从下标 0、1 和 2 开始的后缀排序，会依次得到 `[3, 2, 2]`、`[2, 3, 2]` 和 `[2, 2, 3]`。

- `k = 0`：选择 `i = 2` 可以得到 `[2, 2, 3]`。
- `k = 1`：选择 `i = 1` 可以得到 `[2, 3, 2]`。
- `k = 2, 3, 4`：均无法得到对应的子数组。
- `k = 5`：选择 `i = 0` 可以得到 `[3, 2, 2]`。

因此，答案为 `[1,1,0,0,0,1]`。

**示例 2：**

**输入：** nums = \[5,6,5\], target = \[5,6,5,5,6,5\]

**输出：** \[2,1,0,2\]

**解释：**

对从下标 0 开始的后缀排序，会得到 `[6, 5, 5]`；对从下标 1 或 2 开始的后缀排序，都会得到 `[5, 6, 5]`。

- `k = 0`：选择 `i = 1` 或 `i = 2` 可以得到 `[5, 6, 5]`。
- `k = 1`：选择 `i = 0` 可以得到 `[6, 5, 5]`。
- `k = 2`：无法得到 `[5, 5, 6]`。
- `k = 3`：选择 `i = 1` 或 `i = 2` 可以得到 `[5, 6, 5]`。

因此，答案为 `[2, 1, 0, 2]`。

**提示：**

- `n == nums.length`
- `m == target.length`
- `1 <= n <= m <= 105`
- `1 <= nums[i], target[i] <= 105`

## English Statement

You are given two integer arrays `nums` and `target` of lengths `n` and `m`, respectively, where `n <= m`.

For each index `i`, consider sorting the **suffix** `nums[i..n - 1]` of the original array in **non-increasing order**.

Return an integer array `ans` of length `m - n + 1`, where `ans[k]` is the number of indices `i` for which the resulting array equals `target[k..k + n - 1]`.

A **suffix** of an array is a subarray that begins at any index and extends to its end.

**Example 1:**

**Input:** nums = \[2,2,3\], target = \[2,2,3,2,1,3,2,2\]

**Output:** \[1,1,0,0,0,1\]

**Explanation:**

Sorting the suffix starting at indices 0, 1, and 2 produces `[3, 2, 2]`, `[2, 3, 2]`, and `[2, 2, 3]`, respectively.

- `k = 0`: `[2, 2, 3]` is produced by `i = 2`.
- `k = 1`: `[2, 3, 2]` is produced by `i = 1`.
- `k = 2, 3, 4`: None of the corresponding subarrays can be produced.
- `k = 5`: `[3, 2, 2]` is produced by `i = 0`.

Therefore, the answer is `[1, 1, 0, 0, 0, 1]`.

**Example 2:**

**Input:** nums = \[5,6,5\], target = \[5,6,5,5,6,5\]

**Output:** \[2,1,0,2\]

**Explanation:**

Sorting the suffix starting at index 0 produces `[6, 5, 5]`, while starting at either index 1 or 2 produces `[5, 6, 5]`.

- `k = 0`: `[5, 6, 5]` is produced by `i = 1` and `i = 2`.
- `k = 1`: `[6, 5, 5]` is produced by `i = 0`.
- `k = 2`: `[5, 5, 6]` cannot be produced.
- `k = 3`: `[5, 6, 5]` is produced by `i = 1` and `i = 2`.

Therefore, the answer is `[2, 1, 0, 2]`.

**Constraints:**

- `n == nums.length`
- `m == target.length`
- `1 <= n <= m <= 105`
- `1 <= nums[i], target[i] <= 105`

## Hints

- For one length-`n` window of `target`, a suffix starting at `i` works exactly when the window has the same value frequencies as `nums`, its prefix before `i` matches `nums`, and its suffix from `i` is non-increasing.
- Maintain frequency differences between `nums` and the current window. Track how many values have a nonzero difference so that each window's multiset can be checked without comparing all frequencies.
- Compute the longest matching prefix between `nums` and every suffix of `target` using the Z-function on `nums + [separator] + target`. Choose a separator outside the value range and cap each match length at `n`.
- The longest non-increasing suffix of a window begins immediately after its last adjacent increase. Track the most recent index `j` with `target[j] < target[j + 1]` as the window's right endpoint advances. If that increase is before the window, the entire window is non-increasing.
- For a window starting at `k`, let `p` be its matching-prefix length and `q` the relative start of its longest non-increasing suffix. If the frequencies match, its answer is `max(0, min(p, n - 1) - q + 1)`; otherwise, it is 0.

## Similar Questions

- [统计有效后缀排序的数量 I](https://leetcode.cn/problems/count-valid-suffix-sorts-i/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countSuffix(self, nums: list[int], target: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> countSuffix(vector<int>& nums, vector<int>& target) {
        
    }
};
```
