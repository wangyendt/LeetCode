---
id: "4097"
slug: "minimum-value-of-merged-integers"
difficulty: "Easy"
category: "Algorithms"
tags: []
ac_rate: 67.45230078563412
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-value-of-merged-integers/"
leetcode_com_url: "https://leetcode.com/problems/minimum-value-of-merged-integers/"
---

# 4097. 合并整数后的最小值 / Minimum Value of Merged Integers

## 中文题目

给你一个长度为偶数 `n` 的整数数组 `nums`。

你需要将 `nums` 中的元素两两**合并**：将 `nums[0]` 与 `nums[1]` 合并，将 `nums[2]` 与 `nums[3]` 合并，依此类推，直到将 `nums[n - 2]` 与 `nums[n - 1]` 合并。

返回所有合并后得到的整数中的**最小值**。

**合并**两个整数，是指将第二个整数的所有十进制数位拼接在第一个整数的所有十进制数位之后。

**示例 1：**

**输入：** nums = \[23,55,42,21\]

**输出：** 2355

**解释：**

- 将 `nums[0] = 23` 与 `nums[1] = 55` 合并，得到 2355。
- 将 `nums[2] = 42` 与 `nums[3] = 21` 合并，得到 4221。
- 合并后得到的整数中的最小值为 `min(2355, 4221) = 2355`。

**示例 2：**

**输入：** nums = \[34,7,11,11\]

**输出：** 347

**解释：**

- 将 `nums[0] = 34` 与 `nums[1] = 7` 合并，得到 347。
- 将 `nums[2] = 11` 与 `nums[3] = 11` 合并，得到 1111。
- 合并后得到的整数中的最小值为 `min(347, 1111) = 347`。

**示例 3：**

**输入：** nums = \[9,20\]

**输出：** 920

**解释：**

- 将 `nums[0] = 9` 与 `nums[1] = 20` 合并，得到 920。
- 合并后只有一个整数，因此最小值为 920。

**提示：**

- `2 <= n == nums.length <= 100`
- `n` 为偶数
- `1 <= nums[i] <= 1000`

## English Statement

You are given an integer array `nums` of even length `n`.

You have to **merge** the elements of `nums` in pairs by merging `nums[0]` with `nums[1]`, `nums[2]` with `nums[3]`, and so on, until `nums[n - 2]` with `nums[n - 1]`.

Return the **minimum** value among all the resulting merged integers.

To **merge** two integers, concatenate all the decimal digits of the first integer followed by all the decimal digits of the second integer.

**Example 1:**

**Input:** nums = \[23,55,42,21\]

**Output:** 2355

**Explanation:**

- Merging `nums[0] = 23` and `nums[1] = 55` gives 2355.
- Merging `nums[2] = 42` and `nums[3] = 21` gives 4221.
- The minimum value among the merged numbers is `min(2355, 4221) = 2355`.

**Example 2:**

**Input:** nums = \[34,7,11,11\]

**Output:** 347

**Explanation:**

- Merging `nums[0] = 34` and `nums[1] = 7` gives 347.
- Merging `nums[2] = 11` and `nums[3] = 11` gives 1111.
- The minimum value among the merged numbers is `min(347, 1111) = 347`.

**Example 3:**

**Input:** nums = \[9,20\]

**Output:** 920

**Explanation:**

- Merging `nums[0] = 9` and `nums[1] = 20` gives 920.
- There is only one merged number, so the minimum value is 920.

**Constraints:**

- `2 <= n == nums.length <= 100`
- `n` is even
- `1 <= nums[i] <= 1000`

## Hints

- **1a (Strings)**: For each consecutive pair, concatenate their decimal string representations and convert the result to an integer. Return the smallest result.
- **2a (Arithmetic)**: If the second integer `b` has `d` digits, merging it after `a` gives `a * 10d + b`. Evaluate this for every required pair.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minMergedInteger(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minMergedInteger(vector<int>& nums) {
        
    }
};
```
