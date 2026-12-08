---
id: "2317"
slug: "maximum-xor-after-operations"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","math"]
ac_rate: 85.94220882822195
likes: 62
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-xor-after-operations/"
leetcode_com_url: "https://leetcode.com/problems/maximum-xor-after-operations/"
---

# 2317. 操作后的最大异或和 / Maximum XOR After Operations 

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 。一次操作中，选择 **任意** 非负整数 `x` 和一个下标 `i` ，**更新** `nums[i]` 为 `nums[i] AND (nums[i] XOR x)` 。

注意，`AND` 是逐位与运算，`XOR` 是逐位异或运算。

请你执行 **任意次** 更新操作，并返回 `nums` 中所有元素 **最大** 逐位异或和。

**示例 1：**

```
输入：nums = [3,2,4,6]
输出：7
解释：选择 x = 4 和 i = 3 进行操作，num[3] = 6 AND (6 XOR 4) = 6 AND 2 = 2 。
现在，nums = [3, 2, 4, 2] 且所有元素逐位异或得到 3 XOR 2 XOR 4 XOR 2 = 7 。
可知 7 是能得到的最大逐位异或和。
注意，其他操作可能也能得到逐位异或和 7 。
```

**示例 2：**

```
输入：nums = [1,2,3,9,2]
输出：11
解释：执行 0 次操作。
所有元素的逐位异或和为 1 XOR 2 XOR 3 XOR 9 XOR 2 = 11 。
可知 11 是能得到的最大逐位异或和。
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 108`

## English Statement

You are given a **0-indexed** integer array `nums`. In one operation, select **any** non-negative integer `x` and an index `i`, then **update** `nums[i]` to be equal to `nums[i] AND (nums[i] XOR x)`.

Note that `AND` is the bitwise AND operation and `XOR` is the bitwise XOR operation.

Return *the **maximum** possible bitwise XOR of all elements of* `nums` *after applying the operation **any number** of times*.

**Example 1:**

```
Input: nums = [3,2,4,6]
Output: 7
Explanation: Apply the operation with x = 4 and i = 3, num[3] = 6 AND (6 XOR 4) = 6 AND 2 = 2.
Now, nums = [3, 2, 4, 2] and the bitwise XOR of all the elements = 3 XOR 2 XOR 4 XOR 2 = 7.
It can be shown that 7 is the maximum possible bitwise XOR.
Note that other operations may be used to achieve a bitwise XOR of 7.
```

**Example 2:**

```
Input: nums = [1,2,3,9,2]
Output: 11
Explanation: Apply the operation zero times.
The bitwise XOR of all the elements = 1 XOR 2 XOR 3 XOR 9 XOR 2 = 11.
It can be shown that 11 is the maximum possible bitwise XOR.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 108`

## Hints

- Consider what it means to be able to choose any x for the operation and which integers could be obtained from a given nums\[i\].
- The given operation can unset any bit in nums\[i\].
- The nth bit of the XOR of all the elements is 1 if the nth bit is 1 for an odd number of elements. When can we ensure it is odd?
- Try to set every bit of the result to 1 if possible.

## Similar Questions

- [数组中两个数的最大异或值](https://leetcode.cn/problems/maximum-xor-of-two-numbers-in-an-array/) (Medium)
- [最大异或乘积](https://leetcode.cn/problems/maximum-xor-product/) (Medium)
- [给定操作次数内使剩余元素的或值最小](https://leetcode.cn/problems/minimize-or-of-remaining-elements-using-operations/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def maximumXOR(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumXOR(vector<int>& nums) {
        
    }
};
```
