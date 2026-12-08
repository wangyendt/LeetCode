---
id: "3583"
slug: "count-special-triplets"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 49.71116413412031
likes: 49
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-special-triplets/"
leetcode_com_url: "https://leetcode.com/problems/count-special-triplets/"
---

# 3583. 统计特殊三元组 / Count Special Triplets

## 中文题目

给你一个整数数组 `nums`。

**特殊三元组** 定义为满足以下条件的下标三元组 `(i, j, k)`：

- `0 <= i < j < k < n`，其中 `n = nums.length`
- `nums[i] == nums[j] * 2`
- `nums[k] == nums[j] * 2`

返回数组中 **特殊三元组** 的总数。

由于答案可能非常大，请返回结果对 `109 + 7` 取余数后的值。

**示例 1：**

**输入：** nums = \[6,3,6\]

**输出：** 1

**解释：**

唯一的特殊三元组是 `(i, j, k) = (0, 1, 2)`，其中：

- `nums[0] = 6`, `nums[1] = 3`, `nums[2] = 6`
- `nums[0] = nums[1] * 2 = 3 * 2 = 6`
- `nums[2] = nums[1] * 2 = 3 * 2 = 6`

**示例 2：**

**输入：** nums = \[0,1,0,0\]

**输出：** 1

**解释：**

唯一的特殊三元组是 `(i, j, k) = (0, 2, 3)`，其中：

- `nums[0] = 0`, `nums[2] = 0`, `nums[3] = 0`
- `nums[0] = nums[2] * 2 = 0 * 2 = 0`
- `nums[3] = nums[2] * 2 = 0 * 2 = 0`

**示例 3：**

**输入：** nums = \[8,4,2,8,4\]

**输出：** 2

**解释：**

共有两个特殊三元组：

- `(i, j, k) = (0, 1, 3)`

  - `nums[0] = 8`, `nums[1] = 4`, `nums[3] = 8`
  - `nums[0] = nums[1] * 2 = 4 * 2 = 8`
  - `nums[3] = nums[1] * 2 = 4 * 2 = 8`
- `(i, j, k) = (1, 2, 4)`

  - `nums[1] = 4`, `nums[2] = 2`, `nums[4] = 4`
  - `nums[1] = nums[2] * 2 = 2 * 2 = 4`
  - `nums[4] = nums[2] * 2 = 2 * 2 = 4`

**提示：**

- `3 <= n == nums.length <= 105`
- `0 <= nums[i] <= 105`

## English Statement

You are given an integer array `nums`.

A **special triplet** is defined as a triplet of indices `(i, j, k)` such that:

- `0 <= i < j < k < n`, where `n = nums.length`
- `nums[i] == nums[j] * 2`
- `nums[k] == nums[j] * 2`

Return the total number of **special triplets** in the array.

Since the answer may be large, return it **modulo** `109 + 7`.

**Example 1:**

**Input:** nums = \[6,3,6\]

**Output:** 1

**Explanation:**

The only special triplet is `(i, j, k) = (0, 1, 2)`, where:

- `nums[0] = 6`, `nums[1] = 3`, `nums[2] = 6`
- `nums[0] = nums[1] * 2 = 3 * 2 = 6`
- `nums[2] = nums[1] * 2 = 3 * 2 = 6`

**Example 2:**

**Input:** nums = \[0,1,0,0\]

**Output:** 1

**Explanation:**

The only special triplet is `(i, j, k) = (0, 2, 3)`, where:

- `nums[0] = 0`, `nums[2] = 0`, `nums[3] = 0`
- `nums[0] = nums[2] * 2 = 0 * 2 = 0`
- `nums[3] = nums[2] * 2 = 0 * 2 = 0`

**Example 3:**

**Input:** nums = \[8,4,2,8,4\]

**Output:** 2

**Explanation:**

There are exactly two special triplets:

- `(i, j, k) = (0, 1, 3)`

  - `nums[0] = 8`, `nums[1] = 4`, `nums[3] = 8`
  - `nums[0] = nums[1] * 2 = 4 * 2 = 8`
  - `nums[3] = nums[1] * 2 = 4 * 2 = 8`
- `(i, j, k) = (1, 2, 4)`

  - `nums[1] = 4`, `nums[2] = 2`, `nums[4] = 4`
  - `nums[1] = nums[2] * 2 = 2 * 2 = 4`
  - `nums[4] = nums[2] * 2 = 2 * 2 = 4`

**Constraints:**

- `3 <= n == nums.length <= 105`
- `0 <= nums[i] <= 105`

## Hints

- Use frequency arrays or maps, e.g. `freqPrev` and `freqNext`—to track how many times each value appears before and after the current index.
- For each index `j` in the triplet (`i`,`j`,`k`), compute its contribution to the answer using your freqPrev and freqNext counts.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def specialTriplets(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int specialTriplets(vector<int>& nums) {
        
    }
};
```
