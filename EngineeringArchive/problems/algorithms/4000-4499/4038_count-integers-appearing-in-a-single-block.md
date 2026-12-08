---
id: "4038"
slug: "count-integers-appearing-in-a-single-block"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 54.49368655607824
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-integers-appearing-in-a-single-block/"
leetcode_com_url: "https://leetcode.com/problems/count-integers-appearing-in-a-single-block/"
---

# 4038. 计算单个区间中出现的整数数量 / Count Integers Appearing in a Single Block

## 中文题目

给你一个整数数组 `nums`。

如果整数 `x` 在 `nums` 中的所有出现位置都位于同一个 **连续** 区间内，则称 `x` 为 **特殊整数**。

返回 `nums` 中 **不同** 特殊整数的数量。

**示例 1：**

**输入：** nums = \[1,2,2,1\]

**输出：** 1

**解释：**

- 1 出现在下标 0 和 3，形成了两个分离的区间，因此它不是特殊整数。
- 2 在下标 `[1, 2]` 处形成一个连续区间，因此它是特殊整数。

因此，共有一个特殊整数。

**示例 2：**

**输入：** nums = \[3,3,1,2,2,1\]

**输出：** 2

**解释：**

- 3 在下标 `[0, 1]` 处形成一个连续区间，因此它是特殊整数。
- 1 出现在下标 2 和 5，形成了两个分离的区间，因此它不是特殊整数。
- 2 在下标 `[3, 4]` 处形成一个连续区间，因此它是特殊整数。

因此，共有两个特殊整数。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums`.

An integer `x` is **special** if all occurrences of `x` in `nums` appear in a single **contiguous** block.

Return the number of **distinct** special integers in `nums`.

**Example 1:**

**Input:** nums = \[1,2,2,1\]

**Output:** 1

**Explanation:**

- 1 appears at indices 0 and 3, forming two separate blocks, so it is not special.
- 2 appears in a single contiguous block at indices `[1, 2]`, so it is special.

Therefore, there is one special integer.

**Example 2:**

**Input:** nums = \[3,3,1,2,2,1\]

**Output:** 2

**Explanation:**

- 3 appears in a single contiguous block at indices `[0, 1]`, so it is special.
- 1 appears at indices 2 and 5, forming two separate blocks, so it is not special.
- 2 appears in a single contiguous block at indices `[3, 4]`, so it is special.

Therefore, there are two special integers.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Hints

- For each distinct value `x`, let `l` and `r` be its first and last positions. All occurrences of `x` form one contiguous block exactly when `r - l + 1` equals the frequency of `x`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countSpecialIntegers(vector<int>& nums) {
        
    }
};
```
