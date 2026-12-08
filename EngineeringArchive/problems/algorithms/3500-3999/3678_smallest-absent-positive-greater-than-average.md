---
id: "3678"
slug: "smallest-absent-positive-greater-than-average"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table"]
ac_rate: 40.87327218705594
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/smallest-absent-positive-greater-than-average/"
leetcode_com_url: "https://leetcode.com/problems/smallest-absent-positive-greater-than-average/"
---

# 3678. 大于平均值的最小未出现正整数 / Smallest Absent Positive Greater Than Average

## 中文题目

给你一个整数数组 `nums`。

返回 `nums` 中 **严格大于** `nums` 中所有元素 **平均值** 的 **最小未出现正整数**。

数组的 **平均值** 定义为数组中所有元素的总和除以元素的数量。

**示例 1:**

**输入:** nums = \[3,5\]

**输出:** 6

**解释:**

- `nums` 的平均值是 `(3 + 5) / 2 = 8 / 2 = 4` 。
- 大于 4 的最小未出现正整数是 6。

**示例 2:**

**输入:** nums = \[-1,1,2\]

**输出:** 3

**解释:**

- `nums` 的平均值是 `(-1 + 1 + 2) / 3 = 2 / 3 = 0.667` 。
- 大于 0.667 的最小未出现正整数是 3 。

**示例 3:**

**输入:** nums = \[4,-1\]

**输出:** 2

**解释:**

- `nums` 的平均值是 `(4 + (-1)) / 2 = 3 / 2 = 1.50`。
- 大于 1.50 的最小未出现正整数是 2。

**提示:**

- `1 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`

## English Statement

You are given an integer array `nums`.

Return the **smallest absent positive** integer in `nums` such that it is **strictly greater** than the **average** of all elements in `nums`.

The **average** of an array is defined as the sum of all its elements divided by the number of elements.

**Example 1:**

**Input:** nums = \[3,5\]

**Output:** 6

**Explanation:**

- The average of `nums` is `(3 + 5) / 2 = 8 / 2 = 4`.
- The smallest absent positive integer greater than 4 is 6.

**Example 2:**

**Input:** nums = \[-1,1,2\]

**Output:** 3

**Explanation:**

- ​​​​​​​The average of `nums` is `(-1 + 1 + 2) / 3 = 2 / 3 = 0.667`.
- The smallest absent positive integer greater than 0.667 is 3.

**Example 3:**

**Input:** nums = \[4,-1\]

**Output:** 2

**Explanation:**

- The average of `nums` is `(4 + (-1)) / 2 = 3 / 2 = 1.50`.
- The smallest absent positive integer greater than 1.50 is 2.

**Constraints:**

- `1 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`​​​​​​​

## Hints

- Compute the average, set `x = floor(avg) + 1` (the smallest integer greater than the average).
- Increment `x` until it's not in the array and return it.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def smallestAbsent(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int smallestAbsent(vector<int>& nums) {
        
    }
};
```
