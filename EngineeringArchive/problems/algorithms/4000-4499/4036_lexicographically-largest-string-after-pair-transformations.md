---
id: "4036"
slug: "lexicographically-largest-string-after-pair-transformations"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","bit-manipulation","array","string"]
ac_rate: 57.05093833780161
likes: 0
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/lexicographically-largest-string-after-pair-transformations/"
leetcode_com_url: "https://leetcode.com/problems/lexicographically-largest-string-after-pair-transformations/"
---

# 4036. 字符对转换后字典序最大的字符串 / Lexicographically Largest String After Pair Transformations

## 中文题目

给你一个整数数组 `nums`。

对于 `nums` 中的每个整数 `x`，首先生成一个由 `x` 个小写字母 `'a'` 组成的字符串。

你可以执行以下操作任意次（包括零次）：

- 选择两个 **相邻且相同** 的字母，并将它们替换为字母表中的下一个字母。

例如，`"aa"` 可以替换为 `"b"`，`"bb"` 可以替换为 `"c"`。对 `"zz"` 则无法进行替换。

对于每个 `x`，请你确定可以获得的 **字典序最大** 的字符串。

返回一个字符串数组，其中第 `i` 个字符串是 `nums[i]` 的答案。

在两个字符串不同处的第一个位置，如果字符串 `a` 包含的字母在字母表中的顺序晚于 `b` 中的相应字母，则字符串 `a` **字典序大于** 字符串 `b`。如果前 `min(a.length, b.length)` 个字符相同，则较长的字符串字典序更大。

**示例 1：**

**输入：** nums = \[2,5,7\]

**输出：** \["b","ca","cba"\]

**解释：**

- `nums[0] = 2`：`"aa"` → `"b"`。
- `nums[1] = 5`：`"aaaaa"` → `"baaa"` → `"bba"` → `"ca"`。
- `nums[2] = 7`：`"aaaaaaa"` → `"baaaaa"` → `"bbaaa"` → `"bbba"` → `"cba"`。
- 因此，`ans = ["b", "ca", "cba"]`。

**示例 2：**

**输入：** nums = \[3,9,1\]

**输出：** \["ba","da","a"\]

**解释：**

- `nums[0] = 3`：`"aaa"` → `"ba"`。
- `nums[1] = 9`：`"aaaaaaaaa"` → `"baaaaaaa"` → `"bbaaaaa"` → `"bbbaaa"` → `"bbbba"` → `"cbba"` → `"cca"` → `"da"`。
- `nums[2] = 1`：无法进行任何转换，因此结果为 `"a"`。
- 因此，`ans = ["ba", "da", "a"]`。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 108`

## English Statement

You are given an integer array `nums`.

For each integer `x` in `nums`, start with a string consisting of exactly `x` lowercase `'a'` characters.

You may perform the following operation any number of times (including zero):

- Choose two **adjacent equal** letters and replace them with the next letter in the alphabet.

For example, `"aa"` can be replaced with `"b"`, and `"bb"` can be replaced with `"c"`. The pair `"zz"` cannot be replaced.

For each `x`, determine the **lexicographically largest** string that can be obtained.

Return an array of strings where the `ith` string is the answer for `nums[i]`.

A string `a` is **lexicographically larger** than a string `b` if, at the first position where they differ, `a` contains a letter that appears later in the alphabet than the corresponding letter in `b`. If the first `min(a.length, b.length)` characters are equal, the longer string is lexicographically larger.

**Example 1:**

**Input:** nums = \[2,5,7\]

**Output:** \["b","ca","cba"\]

**Explanation:**

- `nums[0] = 2`: `"aa"` → `"b"`.
- `nums[1] = 5`: `"aaaaa"` → `"baaa"` → `"bba"` → `"ca"`.
- `nums[2] = 7`: `"aaaaaaa"` → `"baaaaa"` → `"bbaaa"` → `"bbba"` → `"cba"`.
- Therefore, `ans = ["b", "ca", "cba"]`.

**Example 2:**

**Input:** nums = \[3,9,1\]

**Output:** \["ba","da","a"\]

**Explanation:**

- `nums[0] = 3`: `"aaa"` → `"ba"`.
- `nums[1] = 9`: `"aaaaaaaaa"` → `"baaaaaaa"` → `"bbaaaaa"` → `"bbbaaa"` → `"bbbba"` → `"cbba"` → `"cca"` → `"da"`.
- `nums[2] = 1`: No transformation can be applied, so the result is `"a"`.
- Therefore, `ans = ["ba", "da", "a"]`.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 108`

## Hints

- A letter that is `k` positions after `'a'` represents a block of `2k` original `'a'` characters. To maximize the string lexicographically, greedily place the largest possible letter first. Remember that multiple `'z'` characters may be needed because `"zz"` cannot be merged further.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def largestString(self, nums: list[int]) -> list[str]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<string> largestString(vector<int>& nums) {
        
    }
};
```
