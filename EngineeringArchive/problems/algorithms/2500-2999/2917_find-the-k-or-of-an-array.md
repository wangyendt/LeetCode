---
id: "2917"
slug: "find-the-k-or-of-an-array"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","array"]
ac_rate: 80.47992164544564
likes: 32
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-k-or-of-an-array/"
leetcode_com_url: "https://leetcode.com/problems/find-the-k-or-of-an-array/"
---

# 2917. 找出数组中的 K-or 值 / Find the K-or of an Array

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` 。让我们通过扩展标准的按位或来介绍 **K-or** 操作。在 K-or 操作中，如果在 `nums` 中，至少存在 `k` 个元素的第 `i` 位值为 1 ，那么 K-or 中的第 `i` 位的值是 1 。

返回 `nums` 的 **K-or** 值。

**示例 1：**

```
输入：nums = [7,12,9,8,9,15], k = 4
输出：9
解释：
用二进制表示 numbers：
```

| **Number** | Bit 3 | Bit 2 | Bit 1 | Bit 0 |
| --- | --- | --- | --- | --- |
| **7** | 0 | 1 | 1 | 1 |
| **12** | 1 | 1 | 0 | 0 |
| **9** | 1 | 0 | 0 | 1 |
| **8** | 1 | 0 | 0 | 0 |
| **9** | 1 | 0 | 0 | 1 |
| **15** | 1 | 1 | 1 | 1 |
| **Result = 9** | 1 | 0 | 0 | 1 |

```
位 0 在 7, 9, 9, 15 中为 1。位 3 在 12, 9, 8, 9, 15 中为 1。 只有位 0 和 3 满足。结果是 (1001)2 = 9。
```

**示例 2：**

```
输入：nums = [2,12,1,11,4,5], k = 6
输出：0
解释：没有位在所有 6 个数字中都为 1，如 k = 6 所需要的。所以，答案为 0。
```

**示例 3：**

```
输入：nums = [10,8,5,9,11,6,8], k = 1
输出：15
解释：因为 k == 1 ，数组的 1-or 等于其中所有元素按位或运算的结果。因此，答案为 10 OR 8 OR 5 OR 9 OR 11 OR 6 OR 8 = 15 。
```

**提示：**

- `1 <= nums.length <= 50`
- `0 <= nums[i] < 231`
- `1 <= k <= nums.length`

## English Statement

You are given an integer array `nums`, and an integer `k`. Let's introduce **K-or** operation by extending the standard bitwise OR. In K-or, a bit position in the result is set to `1` if at least `k` numbers in `nums` have a `1` in that position.

Return *the K-or of* `nums`.

**Example 1:**

**Input:** nums = \[7,12,9,8,9,15\], k = 4

**Output:** 9

**Explanation:**

Represent numbers in binary:

| **Number** | Bit 3 | Bit 2 | Bit 1 | Bit 0 |
| --- | --- | --- | --- | --- |
| **7** | 0 | 1 | 1 | 1 |
| **12** | 1 | 1 | 0 | 0 |
| **9** | 1 | 0 | 0 | 1 |
| **8** | 1 | 0 | 0 | 0 |
| **9** | 1 | 0 | 0 | 1 |
| **15** | 1 | 1 | 1 | 1 |
| **Result = 9** | 1 | 0 | 0 | 1 |

Bit 0 is set in 7, 9, 9, and 15. Bit 3 is set in 12, 9, 8, 9, and 15.  
 Only bits 0 and 3 qualify. The result is `(1001)2 = 9`.

**Example 2:**

**Input:** nums = \[2,12,1,11,4,5\], k = 6

**Output:** 0

**Explanation:** No bit appears as 1 in all six array numbers, as required for K-or with `k = 6`. Thus, the result is 0.

**Example 3:**

**Input:** nums = \[10,8,5,9,11,6,8\], k = 1

**Output:** 15

**Explanation:**  Since `k == 1`, the 1-or of the array is equal to the bitwise OR of all its elements. Hence, the answer is `10 OR 8 OR 5 OR 9 OR 11 OR 6 OR 8 = 15`.

**Constraints:**

- `1 <= nums.length <= 50`
- `0 <= nums[i] < 231`
- `1 <= k <= nums.length`

## Hints

- Fix a `bit` from the range `[0, 31]`, then count the number of elements of `nums` that have `bit` set in them.
- `bit` is set in integer `x` if and only if `2bit AND x == 2bit`, where `AND` is the bitwise `AND` operation.

## Similar Questions

- [比特位计数](https://leetcode.cn/problems/counting-bits/) (Easy)
- [计算 K 置位下标对应元素的和](https://leetcode.cn/problems/sum-of-values-at-indices-with-k-set-bits/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findKOr(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findKOr(vector<int>& nums, int k) {
        
    }
};
```
