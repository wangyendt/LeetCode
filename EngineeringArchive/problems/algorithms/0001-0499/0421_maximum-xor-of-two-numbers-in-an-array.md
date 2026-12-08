---
id: "421"
slug: "maximum-xor-of-two-numbers-in-an-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","trie","array","hash-table"]
ac_rate: 58.92039113774885
likes: 752
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-xor-of-two-numbers-in-an-array/"
leetcode_com_url: "https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/"
---

# 421. 数组中两个数的最大异或值 / Maximum XOR of Two Numbers in an Array

## 中文题目

给你一个整数数组 `nums` ，返回 `nums[i] XOR nums[j]` 的最大运算结果，其中 `0 ≤ i ≤ j < n` 。

**示例 1：**

```
输入：nums = [3,10,5,25,2,8]
输出：28
解释：最大运算结果是 5 XOR 25 = 28.
```

**示例 2：**

```
输入：nums = [14,70,53,83,49,91,36,80,92,51,66,70]
输出：127
```

**提示：**

- `1 <= nums.length <= 2 * 105`
- `0 <= nums[i] <= 231 - 1`

## English Statement

Given an integer array `nums`, return *the maximum result of* `nums[i] XOR nums[j]`, where `0 <= i <= j < n`.

**Example 1:**

```
Input: nums = [3,10,5,25,2,8]
Output: 28
Explanation: The maximum result is 5 XOR 25 = 28.
```

**Example 2:**

```
Input: nums = [14,70,53,83,49,91,36,80,92,51,66,70]
Output: 127
```

**Constraints:**

- `1 <= nums.length <= 2 * 105`
- `0 <= nums[i] <= 231 - 1`

## Hints

_No hints available._

## Similar Questions

- [与数组中元素的最大异或值](https://leetcode.cn/problems/maximum-xor-with-an-element-from-array/) (Hard)
- [操作后的最大异或和](https://leetcode.cn/problems/maximum-xor-after-operations/) (Medium)
- [字符串的前缀分数和](https://leetcode.cn/problems/sum-of-prefix-scores-of-strings/) (Hard)
- [最小异或](https://leetcode.cn/problems/minimize-xor/) (Medium)
- [找出强数对的最大异或值 I](https://leetcode.cn/problems/maximum-strong-pair-xor-i/) (Easy)
- [找出强数对的最大异或值 II](https://leetcode.cn/problems/maximum-strong-pair-xor-ii/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findMaximumXOR(vector<int>& nums) {
        
    }
};
```
