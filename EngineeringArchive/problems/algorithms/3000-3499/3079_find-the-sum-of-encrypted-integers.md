---
id: "3079"
slug: "find-the-sum-of-encrypted-integers"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 78.40854343985868
likes: 11
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-sum-of-encrypted-integers/"
leetcode_com_url: "https://leetcode.com/problems/find-the-sum-of-encrypted-integers/"
---

# 3079. 求出加密整数的和 / Find the Sum of Encrypted Integers

## 中文题目

给你一个整数数组 `nums` ，数组中的元素都是 **正** 整数。定义一个加密函数 `encrypt` ，`encrypt(x)` 将一个整数 `x` 中 **每一个** 数位都用 `x` 中的 **最大** 数位替换。比方说 `encrypt(523) = 555` 且 `encrypt(213) = 333` 。

请你返回数组中所有元素加密后的 **和** 。

**示例 1：**

**输入：**nums = \[1,2,3\]

**输出：**6

**解释：**加密后的元素位 `[1,2,3]` 。加密元素的和为 `1 + 2 + 3 == 6` 。

**示例 2：**

**输入：**nums = \[10,21,31\]

**输出：**66

**解释：**加密后的元素为 `[11,22,33]` 。加密元素的和为 `11 + 22 + 33 == 66` 。

**提示：**

- `1 <= nums.length <= 50`
- `1 <= nums[i] <= 1000`

## English Statement

You are given an integer array `nums` containing **positive** integers. We define a function `encrypt` such that `encrypt(x)` replaces **every** digit in `x` with the **largest** digit in `x`. For example, `encrypt(523) = 555` and `encrypt(213) = 333`.

Return *the **sum** of encrypted elements*.

**Example 1:**

**Input:** nums = \[1,2,3\]

**Output:** 6

**Explanation:** The encrypted elements are `[1,2,3]`. The sum of encrypted elements is `1 + 2 + 3 == 6`.

**Example 2:**

**Input:** nums = \[10,21,31\]

**Output:** 66

**Explanation:** The encrypted elements are `[11,22,33]`. The sum of encrypted elements is `11 + 22 + 33 == 66`.

**Constraints:**

- `1 <= nums.length <= 50`
- `1 <= nums[i] <= 1000`

## Hints

- Encrypted numbers are of the form `11…1 * maxDigit`.

## Similar Questions

- [加密解密字符串](https://leetcode.cn/problems/encrypt-and-decrypt-strings/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumOfEncryptedInt(vector<int>& nums) {
        
    }
};
```
