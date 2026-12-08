---
id: "2845"
slug: "count-of-interesting-subarrays"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","prefix-sum"]
ac_rate: 50.8267937219731
likes: 99
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-of-interesting-subarrays/"
leetcode_com_url: "https://leetcode.com/problems/count-of-interesting-subarrays/"
---

# 2845. 统计趣味子数组的数目 / Count of Interesting Subarrays

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` ，以及整数 `modulo` 和整数 `k` 。

请你找出并统计数组中 **趣味子数组** 的数目。

如果 **子数组** `nums[l..r]` 满足下述条件，则称其为 **趣味子数组** ：

- 在范围 `[l, r]` 内，设 `cnt` 为满足 `nums[i] % modulo == k` 的索引 `i` 的数量。并且 `cnt % modulo == k` 。

以整数形式表示并返回趣味子数组的数目。

**注意：**子数组是数组中的一个连续非空的元素序列。

**示例 1：**

```
输入：nums = [3,2,4], modulo = 2, k = 1
输出：3
解释：在这个示例中，趣味子数组分别是： 
子数组 nums[0..0] ，也就是 [3] 。 
- 在范围 [0, 0] 内，只存在 1 个下标 i = 0 满足 nums[i] % modulo == k 。
- 因此 cnt = 1 ，且 cnt % modulo == k 。
子数组 nums[0..1] ，也就是 [3,2] 。
- 在范围 [0, 1] 内，只存在 1 个下标 i = 0 满足 nums[i] % modulo == k 。
- 因此 cnt = 1 ，且 cnt % modulo == k 。
子数组 nums[0..2] ，也就是 [3,2,4] 。
- 在范围 [0, 2] 内，只存在 1 个下标 i = 0 满足 nums[i] % modulo == k 。
- 因此 cnt = 1 ，且 cnt % modulo == k 。
可以证明不存在其他趣味子数组。因此，答案为 3 。
```

**示例 2：**

```
输入：nums = [3,1,9,6], modulo = 3, k = 0
输出：2
解释：在这个示例中，趣味子数组分别是： 
子数组 nums[0..3] ，也就是 [3,1,9,6] 。
- 在范围 [0, 3] 内，只存在 3 个下标 i = 0, 2, 3 满足 nums[i] % modulo == k 。
- 因此 cnt = 3 ，且 cnt % modulo == k 。
子数组 nums[1..1] ，也就是 [1] 。
- 在范围 [1, 1] 内，不存在下标满足 nums[i] % modulo == k 。
- 因此 cnt = 0 ，且 cnt % modulo == k 。
可以证明不存在其他趣味子数组，因此答案为 2 。
```

**提示：**

- ` 1 <= nums.length <= 105  `
- `1 <= nums[i] <= 109`
- `1 <= modulo <= 109`
- `0 <= k < modulo`

## English Statement

You are given a **0-indexed** integer array `nums`, an integer `modulo`, and an integer `k`.

Your task is to find the count of subarrays that are **interesting**.

A **subarray** `nums[l..r]` is **interesting** if the following condition holds:

- Let `cnt` be the number of indices `i` in the range `[l, r]` such that `nums[i] % modulo == k`. Then, `cnt % modulo == k`.

Return *an integer denoting the count of interesting subarrays.*

**Note:** A subarray is *a contiguous non-empty sequence of elements within an array*.

**Example 1:**

```
Input: nums = [3,2,4], modulo = 2, k = 1
Output: 3
Explanation: In this example the interesting subarrays are: 
The subarray nums[0..0] which is [3]. 
- There is only one index, i = 0, in the range [0, 0] that satisfies nums[i] % modulo == k. 
- Hence, cnt = 1 and cnt % modulo == k.  
The subarray nums[0..1] which is [3,2].
- There is only one index, i = 0, in the range [0, 1] that satisfies nums[i] % modulo == k.  
- Hence, cnt = 1 and cnt % modulo == k.
The subarray nums[0..2] which is [3,2,4]. 
- There is only one index, i = 0, in the range [0, 2] that satisfies nums[i] % modulo == k. 
- Hence, cnt = 1 and cnt % modulo == k. 
It can be shown that there are no other interesting subarrays. So, the answer is 3.
```

**Example 2:**

```
Input: nums = [3,1,9,6], modulo = 3, k = 0
Output: 2
Explanation: In this example the interesting subarrays are: 
The subarray nums[0..3] which is [3,1,9,6]. 
- There are three indices, i = 0, 2, 3, in the range [0, 3] that satisfy nums[i] % modulo == k. 
- Hence, cnt = 3 and cnt % modulo == k. 
The subarray nums[1..1] which is [1]. 
- There is no index, i, in the range [1, 1] that satisfies nums[i] % modulo == k. 
- Hence, cnt = 0 and cnt % modulo == k. 
It can be shown that there are no other interesting subarrays. So, the answer is 2.
```

**Constraints:**

- ` 1 <= nums.length <= 105  `
- `1 <= nums[i] <= 109`
- `1 <= modulo <= 109`
- `0 <= k < modulo`

## Hints

- The problem can be solved using prefix sums.
- Let `count[i]` be the number of indices where `nums[i] % modulo == k` among the first `i` indices.
- `count[0] = 0` and `count[i] = count[i - 1] + (nums[i - 1] % modulo == k ? 1 : 0)` for `i = 1, 2, ..., n`.
- Now we want to calculate for each `i = 1, 2, ..., n`, how many indices `j < i` such that `(count[i] - count[j]) % modulo == k`.
- Rewriting `(count[i] - count[j]) % modulo == k` becomes `count[j] = (count[i] + modulo - k) % modulo`.
- Using a map data structure, for each `i = 0, 1, 2, ..., n`, we just sum up all `map[(count[i] + modulo - k) % modulo]` before increasing `map[count[i] % modulo]`, and the total sum is the final answer.

## Similar Questions

- [和可被 K 整除的子数组](https://leetcode.cn/problems/subarray-sums-divisible-by-k/) (Medium)
- [统计「优美子数组」](https://leetcode.cn/problems/count-number-of-nice-subarrays/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countInterestingSubarrays(self, nums: List[int], modulo: int, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countInterestingSubarrays(vector<int>& nums, int modulo, int k) {
        
    }
};
```
