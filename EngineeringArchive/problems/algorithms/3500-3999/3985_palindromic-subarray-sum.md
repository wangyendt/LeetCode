---
id: "3985"
slug: "palindromic-subarray-sum"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","binary-search","prefix-sum","hash-function"]
ac_rate: 59.164733178654295
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/palindromic-subarray-sum/"
leetcode_com_url: "https://leetcode.com/problems/palindromic-subarray-sum/"
---

# 3985. 回文子数组求和 / Palindromic Subarray Sum

## 中文题目

给你一个整数数组 `nums`。

你的任务是找出 `nums` 中一个 **回文****子数组** 的 **最大** 元素和。

返回这样的子数组的 **最大** 元素和。

**子数组** 是数组中一个连续的 **非空** 元素序列。

如果一个 **子数组** 正着读和反着读都相同，则称其为 **回文** 。

**示例 1：**

**输入：** nums = \[10,10\]

**输出：** 20

**解释：**

整个数组 `[10,10]` 是回文子数组。因此，最大元素和为 `10 + 10 = 20`。

**示例 2：**

**输入：** nums = \[1,2,3,2,1,5,6\]

**输出：** 9

**解释：**

连续子数组 `[1,2,3,2,1]` 是回文子数组。它的元素和为 `1 + 2 + 3 + 2 + 1 = 9`，并且这是最大元素和。

**示例 3：**

**输入：** nums = \[7,1,2,1,7,3,4,3,4\]

**输出：** 18

**解释：**

连续子数组 `[7,1,2,1,7]` 是回文子数组。它的元素和为 `7 + 1 + 2 + 1 + 7 = 18`，并且这是最大元素和。

**示例 4：**

**输入：** nums = \[1,2,3,4,5\]

**输出：** 5

**解释：**

不存在长度大于 1 的回文子数组。数组中的最大元素是 5，因此答案为 5。

**示例 5：**

**输入：** nums = \[1000\]

**输出：** 1000

**解释：**

只包含一个元素的子数组也是回文子数组。因此，答案为 1000。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

Return the maximum possible sum of a subarray of `nums` that is a palindrome.

**Example 1:**

**Input:** nums = \[10,10\]

**Output:** 20

**Explanation:**

The whole array `[10,10]` is a palindrome. Therefore, the maximum sum is `10 + 10 = 20`.

**Example 2:**

**Input:** nums = \[1,2,3,2,1,5,6\]

**Output:** 9

**Explanation:**

The contiguous subarray `[1,2,3,2,1]` is a palindrome. Its sum is `1 + 2 + 3 + 2 + 1 = 9` and it is the maximum sum.

**Example 3:**

**Input:** nums = \[7,1,2,1,7,3,4,3,4\]

**Output:** 18

**Explanation:**

The contiguous subarray `[7,1,2,1,7]` is a palindrome. Its sum is `7 + 1 + 2 + 1 + 7 = 18` and it is the maximum sum.

**Example 4:**

**Input:** nums = \[1,2,3,4,5\]

**Output:** 5

**Explanation:**

No subarray with length greater than 1 is a palindrome. The largest element in the array is 5. Therefore, the answer is 5.

**Example 5:**

**Input:** nums = \[1000\]

**Output:** 1000

**Explanation:**

The subarray with only one element is a palindrome. Therefore, the answer is 1000.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 10​​​​​​​9`

## Hints

- **1a (Manacher).** Since all elements are positive, for any fixed center, the best palindromic subarray is the longest one around that center.
- **1b (Manacher).** Use Manacher's algorithm adapted to arrays to compute the maximum odd-length and even-length palindrome radius for every center.
- **1c (Manacher).** Use prefix sums to compute the sum of each longest palindromic subarray in constant time, and take the maximum.
- **2a (Binary Search + Hashing).** Build rolling hashes for `nums` and for the reversed array. A subarray `nums[l..r]` is a palindrome if its hash equals the hash of the corresponding segment in the reversed array.
- **2b (Binary Search + Hashing).** For each odd and even center, binary search the largest palindrome radius around that center. The check is monotonic because if a larger radius is a palindrome, then every smaller radius around the same center is also a palindrome.
- **2c (Binary Search + Hashing).** After finding the largest radius for a center, use prefix sums to get the sum of that palindromic subarray in constant time.
- **2d (Binary Search + Hashing).** Take the maximum sum over all centers.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def getSum(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long getSum(vector<int>& nums) {
        
    }
};
```
