---
id: "3022"
slug: "minimize-or-of-remaining-elements-using-operations"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","bit-manipulation","array"]
ac_rate: 40.999278499278496
likes: 26
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimize-or-of-remaining-elements-using-operations/"
leetcode_com_url: "https://leetcode.com/problems/minimize-or-of-remaining-elements-using-operations/"
---

# 3022. 给定操作次数内使剩余元素的或值最小 / Minimize OR of Remaining Elements Using Operations

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 和一个整数 `k` 。

一次操作中，你可以选择 `nums` 中满足 `0 <= i < nums.length - 1` 的一个下标 `i` ，并将 `nums[i]` 和 `nums[i + 1]` 替换为数字 `nums[i] & nums[i + 1]` ，其中 `&` 表示按位 `AND` 操作。

请你返回 **至多** `k` 次操作以内，使 `nums` 中所有剩余元素按位 `OR` 结果的 **最小值** 。

**示例 1：**

```
输入：nums = [3,5,3,2,7], k = 2
输出：3
解释：执行以下操作：
1. 将 nums[0] 和 nums[1] 替换为 (nums[0] & nums[1]) ，得到 nums 为 [1,3,2,7] 。
2. 将 nums[2] 和 nums[3] 替换为 (nums[2] & nums[3]) ，得到 nums 为 [1,3,2] 。
最终数组的按位或值为 3 。
3 是 k 次操作以内，可以得到的剩余元素的最小按位或值。
```

**示例 2：**

```
输入：nums = [7,3,15,14,2,8], k = 4
输出：2
解释：执行以下操作：
1. 将 nums[0] 和 nums[1] 替换为 (nums[0] & nums[1]) ，得到 nums 为 [3,15,14,2,8] 。
2. 将 nums[0] 和 nums[1] 替换为 (nums[0] & nums[1]) ，得到 nums 为 [3,14,2,8] 。
3. 将 nums[0] 和 nums[1] 替换为 (nums[0] & nums[1]) ，得到 nums 为 [2,2,8] 。
4. 将 nums[1] 和 nums[2] 替换为 (nums[1] & nums[2]) ，得到 nums 为 [2,0] 。
最终数组的按位或值为 2 。
2 是 k 次操作以内，可以得到的剩余元素的最小按位或值。
```

**示例 3：**

```
输入：nums = [10,7,10,3,9,14,9,4], k = 1
输出：15
解释：不执行任何操作，nums 的按位或值为 15 。
15 是 k 次操作以内，可以得到的剩余元素的最小按位或值。
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] < 230`
- `0 <= k < nums.length`

## English Statement

You are given a **0-indexed** integer array `nums` and an integer `k`.

In one operation, you can pick any index `i` of `nums` such that `0 <= i < nums.length - 1` and replace `nums[i]` and `nums[i + 1]` with a single occurrence of `nums[i] & nums[i + 1]`, where `&` represents the bitwise `AND` operator.

Return *the **minimum** possible value of the bitwise* `OR` *of the remaining elements of* `nums` *after applying **at most*** `k` *operations*.

**Example 1:**

```
Input: nums = [3,5,3,2,7], k = 2
Output: 3
Explanation: Let's do the following operations:
1. Replace nums[0] and nums[1] with (nums[0] & nums[1]) so that nums becomes equal to [1,3,2,7].
2. Replace nums[2] and nums[3] with (nums[2] & nums[3]) so that nums becomes equal to [1,3,2].
The bitwise-or of the final array is 3.
It can be shown that 3 is the minimum possible value of the bitwise OR of the remaining elements of nums after applying at most k operations.
```

**Example 2:**

```
Input: nums = [7,3,15,14,2,8], k = 4
Output: 2
Explanation: Let's do the following operations:
1. Replace nums[0] and nums[1] with (nums[0] & nums[1]) so that nums becomes equal to [3,15,14,2,8]. 
2. Replace nums[0] and nums[1] with (nums[0] & nums[1]) so that nums becomes equal to [3,14,2,8].
3. Replace nums[0] and nums[1] with (nums[0] & nums[1]) so that nums becomes equal to [2,2,8].
4. Replace nums[1] and nums[2] with (nums[1] & nums[2]) so that nums becomes equal to [2,0].
The bitwise-or of the final array is 2.
It can be shown that 2 is the minimum possible value of the bitwise OR of the remaining elements of nums after applying at most k operations.
```

**Example 3:**

```
Input: nums = [10,7,10,3,9,14,9,4], k = 1
Output: 15
Explanation: Without applying any operations, the bitwise-or of nums is 15.
It can be shown that 15 is the minimum possible value of the bitwise OR of the remaining elements of nums after applying at most k operations.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] < 230`
- `0 <= k < nums.length`

## Hints

- From the most significant bit to the least significant bit, maintain the bits that will not be included in the final answer in a variable `mask`.
- For a fixed bit, add it to `mask` then check if there exists some sequence of `k` operations such that ` mask & answer == 0  ` where `answer` is the bitwise-or of the remaining elements of `nums`. If there is no such sequence of operations, remove the current bit from `mask`. How can we perform this check?
- Let `x` be the bitwise-and of all elements of `nums`. If `x AND mask != 0`, there is no sequence of operations that satisfies the condition in the previous hint. This is because even if we perform this operation `n - 1` times on the array, we will end up with `x` as the final element.
- Otherwise, there exists at least one such sequence. It is sufficient to check if the number of operations in such a sequence is less than `k`. Let’s calculate the minimum number of operations in such a sequence.
- Iterate over the array from left to right, if `nums[i] & mask != 0`, apply the operation on index `i`.
- After iterating over all elements, let `x` be the bitwise-and of all elements of `nums`. If `x == 0`, then we have found the minimum number of operations. Otherwise, It can be proven that we need exactly one more operation so that `x == 0`.
- The condition in the second hint is satisfied if and only if the minimum number of operations is less than or equal to `k`.

## Similar Questions

- [操作后的最大异或和](https://leetcode.cn/problems/maximum-xor-after-operations/) (Medium)
- [对数组执行操作使平方和最大](https://leetcode.cn/problems/apply-operations-on-array-to-maximize-sum-of-squares/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def minOrAfterOperations(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minOrAfterOperations(vector<int>& nums, int k) {
        
    }
};
```
