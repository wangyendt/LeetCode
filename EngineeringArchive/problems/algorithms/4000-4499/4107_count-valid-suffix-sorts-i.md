---
id: "4107"
slug: "count-valid-suffix-sorts-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 37.298136645962735
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-valid-suffix-sorts-i/"
leetcode_com_url: "https://leetcode.com/problems/count-valid-suffix-sorts-i/"
---

# 4107. 统计有效后缀排序的数量 I / Count Valid Suffix Sorts I

## 中文题目

给你两个长度均为 `n` 的整数数组 `nums` 和 `target`。

对于每个下标 `i`，考虑将原数组的 **后缀** `nums[i..n - 1]` 按 **非递增顺序** 排序。

返回使排序后的数组等于 `target` 的下标 `i` 的数量。

数组的 **后缀** 是从任意下标开始并延伸至数组末尾的 子数组。

**示例 1：**

**输入：** nums = \[1,2,3\], target = \[3,2,1\]

**输出：** 1

**解释：**

- `i = 0`：排序后的数组为 `[3, 2, 1]`，等于 `target`。
- `i = 1`：排序后的数组为 `[1, 3, 2]`。
- `i = 2`：排序后的数组为 `[1, 2, 3]`。

只有 `i = 0` 符合要求，因此答案为 1。

**示例 2：**

**输入：** nums = \[1,5,6,4,6\], target = \[1,5,6,6,4\]

**输出：** 2

**解释：**

选择 `i = 2` 或 `i = 3`，排序后都会得到 `[1, 5, 6, 6, 4]`。其他下标均无法得到 `target`。因此，答案为 2。

**示例 3：**

**输入：** nums = \[7,6,8\], target = \[8,6,7\]

**输出：** 0

**解释：**

分别对从下标 0、1 和 2 开始的后缀排序，会依次得到 `[8, 7, 6]`、`[7, 8, 6]` 和 `[7, 6, 8]`。它们均不等于 `target`，因此答案为 0。

**提示：**

- `1 <= n == nums.length == target.length <= 105`
- `1 <= nums[i], target[i] <= 105`​​​​​​​​​​​​​​

## English Statement

You are given two integer arrays `nums` and `target`, both of length `n`.

For each index `i`, consider sorting the **suffix** `nums[i..n - 1]` of the original array in **non-increasing order**.

Return the number of indices `i` for which the resulting array is equal to `target`.

A **suffix** of an array is a subarray that begins at any index and extends to the end of the array.

**Example 1:**

**Input:** nums = \[1,2,3\], target = \[3,2,1\]

**Output:** 1

**Explanation:**

- `i = 0`: The resulting array is `[3, 2, 1]`, which equals `target`.
- `i = 1`: The resulting array is `[1, 3, 2]`.
- `i = 2`: The resulting array is `[1, 2, 3]`.

Only `i = 0` is valid, so the answer is 1.

**Example 2:**

**Input:** nums = \[1,5,6,4,6\], target = \[1,5,6,6,4\]

**Output:** 2

**Explanation:**

Choosing either `i = 2` or `i = 3` results in `[1, 5, 6, 6, 4]`. No other index produces `target`. Therefore, the answer is 2.

**Example 3:**

**Input:** nums = \[7,6,8\], target = \[8,6,7\]

**Output:** 0

**Explanation:**

Sorting the suffix starting at indices 0, 1, and 2 produces `[8, 7, 6]`, `[7, 8, 6]`, and `[7, 6, 8]`, respectively. None equals `target`, so the answer is 0.

**Constraints:**

- `1 <= n == nums.length == target.length <= 105`
- `1 <= nums[i], target[i] <= 10​​​​​​​5`​​​​​​​​​​​​​​

## Hints

- Sorting preserves the frequency of every value. If `nums` and `target` have different frequencies, the answer is 0.
- For a chosen index `i`, the prefix before `i` must already match `target`, and `target[i..n - 1]` must be non-increasing. When the full arrays have equal frequencies, these two conditions are sufficient.
- Let `p` be the length of the longest matching prefix, and let `q` be the starting index of the longest non-increasing suffix of `target`. Count the indices satisfying `q <= i <= min(p, n - 1)`.

## Similar Questions

- [统计有效后缀排序的数量 II](https://leetcode.cn/problems/count-valid-suffix-sorts-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countSuffix(self, nums: list[int], target: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countSuffix(vector<int>& nums, vector<int>& target) {
        
    }
};
```
