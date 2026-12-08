---
id: "2859"
slug: "sum-of-values-at-indices-with-k-set-bits"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","array"]
ac_rate: 85.84809512254307
likes: 39
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-values-at-indices-with-k-set-bits/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-values-at-indices-with-k-set-bits/"
---

# 2859. 计算 K 置位下标对应元素的和 / Sum of Values at Indices With K Set Bits

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 和一个整数 `k` 。

请你用整数形式返回 `nums` 中的特定元素之 **和** ，这些特定元素满足：其对应下标的二进制表示中恰存在 `k` 个置位。

整数的二进制表示中的 1 就是这个整数的 **置位** 。

例如，`21` 的二进制表示为 `10101` ，其中有 `3` 个置位。

**示例 1：**

```
输入：nums = [5,10,1,5,2], k = 1
输出：13
解释：下标的二进制表示是： 
0 = 0002
1 = 0012
2 = 0102
3 = 0112
4 = 1002 
下标 1、2 和 4 在其二进制表示中都存在 k = 1 个置位。
因此，答案为 nums[1] + nums[2] + nums[4] = 13 。
```

**示例 2：**

```
输入：nums = [4,3,2,1], k = 2
输出：1
解释：下标的二进制表示是： 
0 = 002
1 = 012
2 = 102
3 = 112
只有下标 3 的二进制表示中存在 k = 2 个置位。
因此，答案为 nums[3] = 1 。
```

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 105`
- `0 <= k <= 10`

## English Statement

You are given a **0-indexed** integer array `nums` and an integer `k`.

Return *an integer that denotes the **sum** of elements in* `nums` *whose corresponding **indices** have **exactly*** `k` *set bits in their binary representation.*

The **set bits** in an integer are the `1`'s present when it is written in binary.

- For example, the binary representation of `21` is `10101`, which has `3` set bits.

**Example 1:**

```
Input: nums = [5,10,1,5,2], k = 1
Output: 13
Explanation: The binary representation of the indices are: 
0 = 0002
1 = 0012
2 = 0102
3 = 0112
4 = 1002 
Indices 1, 2, and 4 have k = 1 set bits in their binary representation.
Hence, the answer is nums[1] + nums[2] + nums[4] = 13.
```

**Example 2:**

```
Input: nums = [4,3,2,1], k = 2
Output: 1
Explanation: The binary representation of the indices are:
0 = 002
1 = 012
2 = 102
3 = 112
Only index 3 has k = 2 set bits in its binary representation.
Hence, the answer is nums[3] = 1.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 105`
- `0 <= k <= 10`

## Hints

- Iterate through the indices `i` in the range `[0, n - 1]`, for each index `i` count the number of bits in its binary representation. If it is `k`, add `nums[i]` to the result.

## Similar Questions

- [比特位计数](https://leetcode.cn/problems/counting-bits/) (Easy)
- [找出数组中的 K-or 值](https://leetcode.cn/problems/find-the-k-or-of-an-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def sumIndicesWithKSetBits(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumIndicesWithKSetBits(vector<int>& nums, int k) {
        
    }
};
```
