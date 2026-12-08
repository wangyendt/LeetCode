---
id: "3712"
slug: "sum-of-elements-with-frequency-divisible-by-k"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 78.72659176029963
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-elements-with-frequency-divisible-by-k/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-elements-with-frequency-divisible-by-k/"
---

# 3712. 出现次数能被 K 整除的元素总和 / Sum of Elements With Frequency Divisible by K

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k`。

请返回一个整数，表示 `nums` 中所有其 **出现次数** 能被 `k` 整除的元素的**总和**；如果没有这样的元素，则返回 0 。

**注意：** 若某个元素在数组中的总出现次数能被 `k` 整除，则它在求和中会被计算 **恰好** 与其出现次数相同的次数。

元素 `x` 的 **出现次数** 指它在数组中出现的次数。

**示例 1：**

**输入：** nums = \[1,2,2,3,3,3,3,4\], k = 2

**输出：** 16

**解释：**

- 数字 1 出现 1 次（奇数次）。
- 数字 2 出现 2 次（偶数次）。
- 数字 3 出现 4 次（偶数次）。
- 数字 4 出现 1 次（奇数次）。

因此总和为 `2 + 2 + 3 + 3 + 3 + 3 = 16`。

**示例 2：**

**输入：** nums = \[1,2,3,4,5\], k = 2

**输出：** 0

**解释：**

没有元素出现偶数次，因此总和为 0。

**示例 3：**

**输入：** nums = \[4,4,4,1,2,3\], k = 3

**输出：** 12

**解释：**

- 数字 1 出现 1 次。
- 数字 2 出现 1 次。
- 数字 3 出现 1 次。
- 数字 4 出现 3 次。

因此总和为 `4 + 4 + 4 = 12`。

**提示：**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- `1 <= k <= 100`

## English Statement

You are given an integer array `nums` and an integer `k`.

Return an integer denoting the **sum** of all elements in `nums` whose **frequency** is divisible by `k`, or 0 if there are no such elements.

**Note:** An element is included in the sum **exactly** as many times as it appears in the array if its total frequency is divisible by `k`.

**Example 1:**

**Input:** nums = \[1,2,2,3,3,3,3,4\], k = 2

**Output:** 16

**Explanation:**

- The number 1 appears once (odd frequency).
- The number 2 appears twice (even frequency).
- The number 3 appears four times (even frequency).
- The number 4 appears once (odd frequency).

So, the total sum is `2 + 2 + 3 + 3 + 3 + 3 = 16`.

**Example 2:**

**Input:** nums = \[1,2,3,4,5\], k = 2

**Output:** 0

**Explanation:**

There are no elements that appear an even number of times, so the total sum is 0.

**Example 3:**

**Input:** nums = \[4,4,4,1,2,3\], k = 3

**Output:** 12

**Explanation:**

- The number 1 appears once.
- The number 2 appears once.
- The number 3 appears once.
- The number 4 appears three times.

So, the total sum is `4 + 4 + 4 = 12`.

**Constraints:**

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- `1 <= k <= 100`

## Hints

- Simulate as described

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumDivisibleByK(vector<int>& nums, int k) {
        
    }
};
```
