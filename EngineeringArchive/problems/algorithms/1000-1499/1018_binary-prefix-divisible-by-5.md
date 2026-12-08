---
id: "1018"
slug: "binary-prefix-divisible-by-5"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","array"]
ac_rate: 50.88065321434975
likes: 184
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/binary-prefix-divisible-by-5/"
leetcode_com_url: "https://leetcode.com/problems/binary-prefix-divisible-by-5/"
---

# 1018. 可被 5 整除的二进制前缀 / Binary Prefix Divisible By 5

## 中文题目

给定一个二进制数组 `nums` ( **索引从0开始** )。

我们将`xi` 定义为其二进制表示形式为子数组 `nums[0..i]` (从最高有效位到最低有效位)。

- 例如，如果 `nums =[1,0,1]` ，那么 `x0 = 1`, `x1 = 2`, 和 `x2 = 5`。

返回布尔值列表 `answer`，只有当 `xi` 可以被 `5` 整除时，答案 `answer[i]` 为 `true`，否则为 `false`。

**示例 1：**

```
输入：nums = [0,1,1]
输出：[true,false,false]
解释：
输入数字为 0, 01, 011；也就是十进制中的 0, 1, 3 。只有第一个数可以被 5 整除，因此 answer[0] 为 true 。
```

**示例 2：**

```
输入：nums = [1,1,1]
输出：[false,false,false]
```

**提示：**

- `1 <= nums.length <= 105`<sup> </sup>
- `nums[i]` 仅为 `0` 或 `1`

## English Statement

You are given a binary array `nums` (**0-indexed**).

We define `xi` as the number whose binary representation is the subarray `nums[0..i]` (from most-significant-bit to least-significant-bit).

- For example, if `nums = [1,0,1]`, then `x0 = 1`, `x1 = 2`, and `x2 = 5`.

Return *an array of booleans* `answer` *where* `answer[i]` *is* `true` *if* `xi` *is divisible by* `5`.

**Example 1:**

```
Input: nums = [0,1,1]
Output: [true,false,false]
Explanation: The input numbers in binary are 0, 01, 011; which are 0, 1, and 3 in base-10.
Only the first number is divisible by 5, so answer[0] is true.
```

**Example 2:**

```
Input: nums = [1,1,1]
Output: [false,false,false]
```

**Constraints:**

- `1 <= nums.length <= 105`
- `nums[i]` is either `0` or `1`.

## Hints

- If X is the first i digits of the array as a binary number, then 2X + A\[i\] is the first i+1 digits.

## Similar Questions

- [可被三整除的偶数的平均值](https://leetcode.cn/problems/average-value-of-even-numbers-that-are-divisible-by-three/) (Easy)
- [找出可整除性得分最大的整数](https://leetcode.cn/problems/find-the-maximum-divisibility-score/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def prefixesDivBy5(self, nums: List[int]) -> List[bool]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<bool> prefixesDivBy5(vector<int>& nums) {
        
    }
};
```
