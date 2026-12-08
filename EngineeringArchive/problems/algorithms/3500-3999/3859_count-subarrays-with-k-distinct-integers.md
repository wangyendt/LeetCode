---
id: "3859"
slug: "count-subarrays-with-k-distinct-integers"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","counting","sliding-window"]
ac_rate: 37.865810135617416
likes: 16
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-subarrays-with-k-distinct-integers/"
leetcode_com_url: "https://leetcode.com/problems/count-subarrays-with-k-distinct-integers/"
---

# 3859. 统计包含 K 个不同整数的子数组 / Count Subarrays With K Distinct Integers

## 中文题目

给你一个整数数组 `nums` 和两个整数 `k` 和 `m`。

返回一个整数，表示满足以下条件的 **子数组** 的数量：

- 子数组 **恰好** 包含 ​​​​​​​`k` 个**不同的** 整数。
- 在子数组中，每个 **不同的** 整数 **至少** 出现 `m` 次。

**子数组** 是数组中一个连续的、**非空** 元素序列。

**示例 1：**

**输入：** nums = \[1,2,1,2,2\], k = 2, m = 2

**输出：** 2

**解释：**

满足条件的子数组为：

| 子数组 | 不同整数 | 频率 |
| --- | --- | --- |
| \[1, 2, 1, 2\] | {1, 2} → 2 | {1: 2, 2: 2} |
| \[1, 2, 1, 2, 2\] | {1, 2} → 2 | {1: 2, 2: 3} |

因此，答案是 2。

**示例 2：**

**输入：** nums = \[3,1,2,4\], k = 2, m = 1

**输出：** 3

**解释：**

满足条件的子数组为：

| 子数组 | 不同整数 | 频率 |
| --- | --- | --- |
| \[3, 1\] | {3, 1} → 2 | {3: 1, 1: 1} |
| \[1, 2\] | {1, 2} → 2 | {1: 1, 2: 1} |
| \[2, 4\] | {2, 4} → 2 | {2: 1, 4: 1} |

因此，答案是 3。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= k, m <= nums.length`

## English Statement

You are given an integer array `nums` and two integers `k` and `m`.

Return an integer denoting the count of **subarrays** of `nums` such that:

- The subarray contains **exactly** `k` **distinct** integers.
- Within the subarray, each **distinct** integer appears **at least** `m` times.

**Example 1:**

**Input:** nums = \[1,2,1,2,2\], k = 2, m = 2

**Output:** 2

**Explanation:**

The possible subarrays with `k = 2` distinct integers, each appearing at least `m = 2` times are:

| Subarray | Distinct<br> numbers | Frequency |
| --- | --- | --- |
| \[1, 2, 1, 2\] | {1, 2} → 2 | {1: 2, 2: 2} |
| \[1, 2, 1, 2, 2\] | {1, 2} → 2 | {1: 2, 2: 3} |

Thus, the answer is 2.

**Example 2:**

**Input:** nums = \[3,1,2,4\], k = 2, m = 1

**Output:** 3

**Explanation:**

The possible subarrays with `k = 2` distinct integers, each appearing at least `m = 1` times are:

| Subarray | Distinct<br> numbers | Frequency |
| --- | --- | --- |
| \[3, 1\] | {3, 1} → 2 | {3: 1, 1: 1} |
| \[1, 2\] | {1, 2} → 2 | {1: 1, 2: 1} |
| \[2, 4\] | {2, 4} → 2 | {2: 1, 4: 1} |

Thus, the answer is 3.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 105`
- `1 <= k, m <= nums.length`

## Hints

- Use sliding window.
- Use the reduction: `answer = at_most(k) - at_most(k-1)`. `at_most(K)` = number of subarrays with `<= K` distinct values where every present value appears `>= m` times.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countSubarrays(self, nums: list[int], k: int, m: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countSubarrays(vector<int>& nums, int k, int m) {
        
    }
};
```
