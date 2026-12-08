---
id: "1980"
slug: "find-unique-binary-string"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","string","backtracking"]
ac_rate: 69.86592246557059
likes: 59
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-unique-binary-string/"
leetcode_com_url: "https://leetcode.com/problems/find-unique-binary-string/"
---

# 1980. 找出不同的二进制字符串 / Find Unique Binary String

## 中文题目

给你一个字符串数组 `nums` ，该数组由 `n` 个 **互不相同** 的二进制字符串组成，且每个字符串长度都是 `n` 。请你找出并返回一个长度为 `n` 且 **没有出现** 在 `nums` 中的二进制字符串*。*如果存在多种答案，只需返回 **任意一个** 即可。

**示例 1：**

```
输入：nums = ["01","10"]
输出："11"
解释："11" 没有出现在 nums 中。"00" 也是正确答案。
```

**示例 2：**

```
输入：nums = ["00","01"]
输出："11"
解释："11" 没有出现在 nums 中。"10" 也是正确答案。
```

**示例 3：**

```
输入：nums = ["111","011","001"]
输出："101"
解释："101" 没有出现在 nums 中。"000"、"010"、"100"、"110" 也是正确答案。
```

**提示：**

- `n == nums.length`
- `1 <= n <= 16`
- `nums[i].length == n`
- ` nums[i]  `为 `'0'` 或 `'1'`
- `nums` 中的所有字符串 **互不相同**

## English Statement

Given an array of strings `nums` containing `n` **unique** binary strings each of length `n`, return *a binary string of length* `n` *that **does not appear** in* `nums`*. If there are multiple answers, you may return **any** of them*.

**Example 1:**

```
Input: nums = ["01","10"]
Output: "11"
Explanation: "11" does not appear in nums. "00" would also be correct.
```

**Example 2:**

```
Input: nums = ["00","01"]
Output: "11"
Explanation: "11" does not appear in nums. "10" would also be correct.
```

**Example 3:**

```
Input: nums = ["111","011","001"]
Output: "101"
Explanation: "101" does not appear in nums. "000", "010", "100", and "110" would also be correct.
```

**Constraints:**

- `n == nums.length`
- `1 <= n <= 16`
- `nums[i].length == n`
- ` nums[i]  `is either `'0'` or `'1'`.
- All the strings of `nums` are **unique**.

## Hints

- We can convert the given strings into base 10 integers.
- Can we use recursion to generate all possible strings?

## Similar Questions

- [丢失的数字](https://leetcode.cn/problems/missing-number/) (Easy)
- [找到所有数组中消失的数字](https://leetcode.cn/problems/find-all-numbers-disappeared-in-an-array/) (Easy)
- [黑名单中的随机数](https://leetcode.cn/problems/random-pick-with-blacklist/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def findDifferentBinaryString(self, nums: list[str]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string findDifferentBinaryString(vector<string>& nums) {
        
    }
};
```
