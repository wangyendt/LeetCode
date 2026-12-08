---
id: "3909"
slug: "compare-sums-of-bitonic-parts"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 68.65424430641822
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/compare-sums-of-bitonic-parts/"
leetcode_com_url: "https://leetcode.com/problems/compare-sums-of-bitonic-parts/"
---

# 3909. 比较双调部分的和 / Compare Sums of Bitonic Parts

## 中文题目

给你一个长度为 `n` 的 **双调** 数组 `nums`。

将数组分为 **两** 部分：

- **递增部分**：从下标 0 到峰值元素（包含）。
- **递减部分**：从峰值元素到下标 `n - 1`（包含）。

峰值元素同时属于这两部分。

返回：

- 如果 **递增** 部分的和更大，返回 0。
- 如果 **递减** 部分的和更大，返回 1。
- 如果两部分的和 **相等**，返回 -1。

**注意**：

- **双调** 数组是指在达到 **单个峰值** 元素之前 **严格递增**，然后 **严格递减** 的数组。
- 如果一个数组的每个元素都 **严格大于** 它的 **前一个** 元素（如果存在），则称该数组是 **严格递增** 的。
- 如果一个数组的每个元素都 **严格小于** 它的 **前一个** 元素（如果存在），则称该数组是 **严格递减** 的。

**示例 1：**

**输入：** nums = \[1,3,2,1\]

**输出：** 1

**解释：**

- 峰值元素是 `nums[1] = 3`
- 递增部分 = `[1, 3]`，和为 `1 + 3 = 4`
- 递减部分 = `[3, 2, 1]`，和为 `3 + 2 + 1 = 6`
- 因为递减部分的和更大，返回 1。

**示例 2：**

**输入：** nums = \[2,4,5,2\]

**输出：** 0

**解释：**

- 峰值元素是 `nums[2] = 5`
- 递增部分 = `[2, 4, 5]`，和为 `2 + 4 + 5 = 11`
- 递减部分 = `[5, 2]`，和为 `5 + 2 = 7`
- 因为递增部分的和更大，返回 0。

**示例 3：**

**输入：** nums = \[1,2,4,3\]

**输出：** -1

**解释：**

- 峰值元素是 `nums[2] = 4`
- 递增部分 = `[1, 2, 4]`，和为 `1 + 2 + 4 = 7`
- 递减部分 = `[4, 3]`，和为 `4 + 3 = 7`
- 因为两部分的和相等，返回 -1。

**提示：**

- `3 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`
- `nums` 是一个双调数组。

## English Statement

You are given a **bitonic** array `nums` of length `n`.

Split the array into **two** parts:

- **Ascending part**: from index 0 to the peak element (inclusive).
- **Descending part**: from the peak element to index `n - 1` (inclusive).

The peak element belongs to both parts.

Return:

- 0 if the sum of the **ascending** part is greater.
- 1 if the sum of the **descending** part is greater.
- -1 if both sums are **equal**.

**Notes**:

- A **bitonic** array is an array that is **strictly increasing** up to a **single peak** element and then **strictly decreasing**.
- An array is said to be **strictly increasing** if each element is **strictly greater** than its **previous** one (if exists).
- An array is said to be **strictly decreasing** if each element is **strictly smaller** than its **previous** one (if exists).

**Example 1:**

**Input:** nums = \[1,3,2,1\]

**Output:** 1

**Explanation:**

- Peak element is `nums[1] = 3`
- Ascending part = `[1, 3]`, sum is `1 + 3 = 4`
- Descending part = `[3, 2, 1]`, sum is `3 + 2 + 1 = 6`
- Since the descending part has a larger sum, return 1.

**Example 2:**

**Input:** nums = \[2,4,5,2\]

**Output:** 0

**Explanation:**

- Peak element is `nums[2] = 5`
- Ascending part = `[2, 4, 5]`, sum is `2 + 4 + 5 = 11`
- Descending part = `[5, 2]`, sum is `5 + 2 = 7`
- Since the ascending part has a larger sum, return 0.

**Example 3:**

**Input:** nums = \[1,2,4,3\]

**Output:** -1

**Explanation:**

- Peak element is `nums[2] = 4`
- Ascending part = `[1, 2, 4]`, sum is `1 + 2 + 4 = 7`
- Descending part = `[4, 3]`, sum is `4 + 3 = 7`
- Since both parts have equal sums, return -1.

**Constraints:**

- `3 <= n == nums.length <= 105`
- `1 <= nums[i] <= 109`
- `nums` is a bitonic array.

## Hints

- Find the peak (maximum element) in one pass.
- Compute total sum, then derive ascending and descending sums using the peak index.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def compareBitonicSums(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int compareBitonicSums(vector<int>& nums) {
        
    }
};
```
