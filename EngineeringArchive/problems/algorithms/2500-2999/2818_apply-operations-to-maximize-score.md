---
id: "2818"
slug: "apply-operations-to-maximize-score"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","greedy","array","math","number-theory","sorting","monotonic-stack"]
ac_rate: 46.33525061626951
likes: 51
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/apply-operations-to-maximize-score/"
leetcode_com_url: "https://leetcode.com/problems/apply-operations-to-maximize-score/"
---

# 2818. 操作使得分最大 / Apply Operations to Maximize Score

## 中文题目

给你一个长度为 `n` 的正整数数组 `nums` 和一个整数 `k` 。

一开始，你的分数为 `1` 。你可以进行以下操作至多 `k` 次，目标是使你的分数最大：

- 选择一个之前没有选过的 **非空** 子数组 `nums[l, ..., r]` 。
- 从 `nums[l, ..., r]` 里面选择一个 **质数分数** 最高的元素 `x` 。如果多个元素质数分数相同且最高，选择下标最小的一个。
- 将你的分数乘以 `x` 。

`nums[l, ..., r]` 表示 `nums` 中起始下标为 `l` ，结束下标为 `r` 的子数组，两个端点都包含。

一个整数的 **质数分数** 等于 `x` 不同质因子的数目。比方说， `300` 的质数分数为 `3` ，因为 `300 = 2 * 2 * 3 * 5 * 5` 。

请你返回进行至多 `k` 次操作后，可以得到的 **最大分数** 。

由于答案可能很大，请你将结果对 `109 + 7` 取余后返回。

**示例 1：**

```
输入：nums = [8,3,9,3,8], k = 2
输出：81
解释：进行以下操作可以得到分数 81 ：
- 选择子数组 nums[2, ..., 2] 。nums[2] 是子数组中唯一的元素。所以我们将分数乘以 nums[2] ，分数变为 1 * 9 = 9 。
- 选择子数组 nums[2, ..., 3] 。nums[2] 和 nums[3] 质数分数都为 1 ，但是 nums[2] 下标更小。所以我们将分数乘以 nums[2] ，分数变为 9 * 9 = 81 。
81 是可以得到的最高得分。
```

**示例 2：**

```
输入：nums = [19,12,14,6,10,18], k = 3
输出：4788
解释：进行以下操作可以得到分数 4788 ：
- 选择子数组 nums[0, ..., 0] 。nums[0] 是子数组中唯一的元素。所以我们将分数乘以 nums[0] ，分数变为 1 * 19 = 19 。
- 选择子数组 nums[5, ..., 5] 。nums[5] 是子数组中唯一的元素。所以我们将分数乘以 nums[5] ，分数变为 19 * 18 = 342 。
- 选择子数组 nums[2, ..., 3] 。nums[2] 和 nums[3] 质数分数都为 2，但是 nums[2] 下标更小。所以我们将分数乘以 nums[2] ，分数变为  342 * 14 = 4788 。
4788 是可以得到的最高的分。
```

**提示：**

- `1 <= nums.length == n <= 105`
- `1 <= nums[i] <= 105`
- `1 <= k <= min(n * (n + 1) / 2, 109)`

## English Statement

You are given an array `nums` of `n` positive integers and an integer `k`.

Initially, you start with a score of `1`. You have to maximize your score by applying the following operation at most `k` times:

- Choose any **non-empty** subarray `nums[l, ..., r]` that you haven't chosen previously.
- Choose an element `x` of `nums[l, ..., r]` with the highest **prime score**. If multiple such elements exist, choose the one with the smallest index.
- Multiply your score by `x`.

Here, `nums[l, ..., r]` denotes the subarray of `nums` starting at index `l` and ending at the index `r`, both ends being inclusive.

The **prime score** of an integer `x` is equal to the number of distinct prime factors of `x`. For example, the prime score of `300` is `3` since `300 = 2 * 2 * 3 * 5 * 5`.

Return *the **maximum possible score** after applying at most* `k` *operations*.

Since the answer may be large, return it modulo `109 + 7`.

**Example 1:**

```
Input: nums = [8,3,9,3,8], k = 2
Output: 81
Explanation: To get a score of 81, we can apply the following operations:
- Choose subarray nums[2, ..., 2]. nums[2] is the only element in this subarray. Hence, we multiply the score by nums[2]. The score becomes 1 * 9 = 9.
- Choose subarray nums[2, ..., 3]. Both nums[2] and nums[3] have a prime score of 1, but nums[2] has the smaller index. Hence, we multiply the score by nums[2]. The score becomes 9 * 9 = 81.
It can be proven that 81 is the highest score one can obtain.
```

**Example 2:**

```
Input: nums = [19,12,14,6,10,18], k = 3
Output: 4788
Explanation: To get a score of 4788, we can apply the following operations: 
- Choose subarray nums[0, ..., 0]. nums[0] is the only element in this subarray. Hence, we multiply the score by nums[0]. The score becomes 1 * 19 = 19.
- Choose subarray nums[5, ..., 5]. nums[5] is the only element in this subarray. Hence, we multiply the score by nums[5]. The score becomes 19 * 18 = 342.
- Choose subarray nums[2, ..., 3]. Both nums[2] and nums[3] have a prime score of 2, but nums[2] has the smaller index. Hence, we multipy the score by nums[2]. The score becomes 342 * 14 = 4788.
It can be proven that 4788 is the highest score one can obtain.
```

**Constraints:**

- `1 <= nums.length == n <= 105`
- `1 <= nums[i] <= 105`
- `1 <= k <= min(n * (n + 1) / 2, 109)`

## Hints

- Calculate `nums[i]`'s prime score `s[i]` by factoring in `O(sqrt(nums[i]))` time.
- For each `nums[i]`, find the nearest index `left[i]` on the left (if any) such that `s[left[i]] >= s[i]`. if none is found, set `left[i]` to `-1`. Similarly, find the nearest index `right[i]` on the right (if any) such that `s[right[i]] > s[i]`. If none is found, set `right[i]` to `n`.
- Use a monotonic stack to compute `right[i]` and `left[i]`.
- For each index `i`, if `left[i] + 1 <= l <= i <= r <= right[i] - 1`, then `s[i]` is the maximum value in the range `[l, r]`. For this particular `i`, there are `ranges[i] = (i - left[i]) * (right[i] - i)` ranges where index `i` will be chosen.
- Loop over all elements of `nums` by non-increasing prime score, each element will be chosen `min(ranges[i], remainingK)` times, where `reaminingK` denotes the number of remaining operations. Therefore, the score will be multiplied by `s[i]^min(ranges[i],remainingK)`.
- Use fast exponentiation to quickly calculate `A^B mod C`.

## Similar Questions

- [下一个更大元素 IV](https://leetcode.cn/problems/next-greater-element-iv/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maximumScore(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumScore(vector<int>& nums, int k) {
        
    }
};
```
