---
id: "4039"
slug: "sum-of-decoded-numbers"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math","simulation"]
ac_rate: 49.1869918699187
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-decoded-numbers/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-decoded-numbers/"
---

# 4039. 解码值之和 / Sum of Decoded Numbers

## 中文题目

给你一个整数数组 `nums`。

每个 `nums[i]` 都是一个 **编码后的** 整数，表示两个正整数 `xi` 和 `yi`。要解码 `nums[i]`，定义：

- `widthi = nums[i] % 10`。
- `di = floor(nums[i] / 10)`。
- `xi` 为由 `di` 的十进制表示中前 `widthi` 位数字组成的整数。
- `yi` 为由 `di` 的十进制表示中剩余所有数字组成的整数。

保证 `di` 的十进制表示包含的数字位数大于 `widthi`。因此，`xi` 和 `yi` 都至少包含一位数字。

`nums[i]` 的 **解码值** 为 `xiyi`。

返回 `nums` 中所有元素的解码值之和，并对 `109 + 7` 取模。

`floor()` 函数返回除法结果的整数部分。

**示例 1：**

**输入：** nums = \[231\]

**输出：** 8

**解释：**

- 对于 231，有 `width = 1`、`d = 23`、`x = 2`、`y = 3`。
- 231 的解码值为 `23 = 8`。
- 由于 `nums` 中只有一个元素，因此所有解码值之和为 8。

**示例 2：**

**输入：** nums = \[2522,2101\]

**输出：** 1649

**解释：**

- 对于 2522，有 `width = 2`、`d = 252`、`x = 25`、`y = 2`。
- 2522 的解码值为 `252 = 625`。
- 对于 2101，有 `width = 1`、`d = 210`、`x = 2`、`y = 10`。
- 2101 的解码值为 `210 = 1024`。
- 所有解码值之和为 `625 + 1024 = 1649`。

**示例 3：**

**输入：** nums = \[2301\]

**输出：** 73741817

**解释：**

- 对于 2301，有 `width = 1`、`d = 230`、`x = 2`、`y = 30`。
- 其解码值为 `230 = 1073741824`。
- 因此，答案为 `1073741824 modulo (109 + 7) = 73741817`。

**提示：**

- `1 <= nums.length <= 105`
- `100 < nums[i] < 1015`
- `1 <= widthi <= 9`
- `1 <= xi, yi < 109`
- 用于构成 `xi` 和 `yi` 的数字序列均不包含前导零。
- 保证 `nums` 中的每个元素都是有效的编码整数。

## English Statement

You are given an integer array `nums`.

Each `nums[i]` is an **encoded** integer representing two positive integers `xi` and `yi`. To decode `nums[i]`, define:

- `widthi = nums[i] % 10`.
- `di = floor(nums[i] / 10)`.
- `xi` as the integer formed by the first `widthi` digits of the decimal representation of `di`.
- `yi` as the integer formed by all remaining digits of the decimal representation of `di`.

It is guaranteed that the decimal representation of `di` contains more than `widthi` digits. Therefore, both `xi` and `yi` contain at least one digit.

The **decoded value** of `nums[i]` is `xiyi`.

Return the sum of the decoded values of all elements in `nums`, modulo `109 + 7`.

The `floor()` function returns the integer part of the division.

**Example 1:**

**Input:** nums = \[231\]

**Output:** 8

**Explanation:**

- For 231, we have `width = 1`, `d = 23`, `x = 2`, and `y = 3`.
- The decoded value of 231 is `23 = 8`.
- Since there is only one element in `nums`, the sum of the decoded values is 8.

**Example 2:**

**Input:** nums = \[2522,2101\]

**Output:** 1649

**Explanation:**

- For 2522, we have `width = 2`, `d = 252`, `x = 25`, and `y = 2`.
- The decoded value of 2522 is `252 = 625`.
- For 2101, we have `width = 1`, `d = 210`, `x = 2`, and `y = 10`.
- The decoded value of 2101 is `210 = 1024`.
- The sum of the decoded values is `625 + 1024 = 1649`.

**Example 3:**

**Input:** nums = \[2301\]

**Output:** 73741817

**Explanation:**

- For 2301, we have `width = 1`, `d = 230`, `x = 2`, and `y = 30`.
- The decoded value is `230 = 1073741824`.
- Therefore, the answer is `1073741824 modulo (109 + 7) = 73741817`.

**Constraints:**

- `1 <= nums.length <= 105`
- `100 < nums[i] < 1015`
- `1 <= widthi <= 9`
- `1 <= xi, yi < 109`
- The digit sequences used to form `xi` and `yi` do not have leading zeros.
- It is guaranteed that every element in `nums` is a valid encoded integer.

## Hints

- After removing the final digit `widthi`, determine the power of 10 that separates the first `widthi` decimal digits of `di` from the remaining digits.
- Once `xi` and `yi` are decoded, use binary exponentiation to compute `xiyi` modulo `109 + 7`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def sumDecoded(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int sumDecoded(vector<long long>& nums) {
        
    }
};
```
