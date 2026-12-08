---
id: "3618"
slug: "split-array-by-prime-indices"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","number-theory"]
ac_rate: 59.15797049298309
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/split-array-by-prime-indices/"
leetcode_com_url: "https://leetcode.com/problems/split-array-by-prime-indices/"
---

# 3618. 根据质数下标分割数组 / Split Array by Prime Indices

## 中文题目

给你一个整数数组 `nums`。

根据以下规则将 `nums` 分割成两个数组 `A` 和 `B`：

- `nums` 中位于 **质数** 下标的元素必须放入数组 `A`。
- 所有其他元素必须放入数组 `B`。

返回两个数组和的 **绝对** 差值：`|sum(A) - sum(B)|`。

**质数** 是一个大于 1 的自然数，它只有两个因子，1和它本身。

**注意**：空数组的和为 0。

**示例 1:**

**输入:** nums = \[2,3,4\]

**输出:** 1

**解释:**

- 数组中唯一的质数下标是 2，所以 `nums[2] = 4` 被放入数组 `A`。
- 其余元素 `nums[0] = 2` 和 `nums[1] = 3` 被放入数组 `B`。
- `sum(A) = 4`，`sum(B) = 2 + 3 = 5`。
- 绝对差值是 `|4 - 5| = 1`。

**示例 2:**

**输入:** nums = \[-1,5,7,0\]

**输出:** 3

**解释:**

- 数组中的质数下标是 2 和 3，所以 `nums[2] = 7` 和 `nums[3] = 0` 被放入数组 `A`。
- 其余元素 `nums[0] = -1` 和 `nums[1] = 5` 被放入数组 `B`。
- `sum(A) = 7 + 0 = 7`，`sum(B) = -1 + 5 = 4`。
- 绝对差值是 `|7 - 4| = 3`。

**提示:**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

Split `nums` into two arrays `A` and `B` using the following rule:

- Elements at **prime** indices in `nums` must go into array `A`.
- All other elements must go into array `B`.

Return the **absolute** difference between the sums of the two arrays: `|sum(A) - sum(B)|`.

**Note:** An empty array has a sum of 0.

**Example 1:**

**Input:** nums = \[2,3,4\]

**Output:** 1

**Explanation:**

- The only prime index in the array is 2, so `nums[2] = 4` is placed in array `A`.
- The remaining elements, `nums[0] = 2` and `nums[1] = 3` are placed in array `B`.
- `sum(A) = 4`, `sum(B) = 2 + 3 = 5`.
- The absolute difference is `|4 - 5| = 1`.

**Example 2:**

**Input:** nums = \[-1,5,7,0\]

**Output:** 3

**Explanation:**

- The prime indices in the array are 2 and 3, so `nums[2] = 7` and `nums[3] = 0` are placed in array `A`.
- The remaining elements, `nums[0] = -1` and `nums[1] = 5` are placed in array `B`.
- `sum(A) = 7 + 0 = 7`, `sum(B) = -1 + 5 = 4`.
- The absolute difference is `|7 - 4| = 3`.

**Constraints:**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## Hints

- Generate all primes up to `nums.length` (e.g., with the Sieve of Eratosthenes).
- Iterate through `nums`, adding `nums[i]` to `sumA` if `i` is prime, otherwise to `sumB`, then return `|sumA - sumB|`.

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
