---
id: "4059"
slug: "lexicographically-largest-power-array"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","bit-manipulation","array"]
ac_rate: 44.32397959183673
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/lexicographically-largest-power-array/"
leetcode_com_url: "https://leetcode.com/problems/lexicographically-largest-power-array/"
---

# 4059. 字典序最大的答案数组 / Lexicographically Largest Power Array

## 中文题目

给你一个长度为 `n` 的整数数组 `nums`。你可以重新排列其中的元素以形成任意 **排列** `perm`。

定义一个长度为 15 的数组 `power`。对于每个 `0 <= i < 15`，考查 `perm` 的前 `j` 个元素的第 `(14 - i)` 位，`power[i]` 是满足这些位全为 `1` 的最大整数 `j`（其中 `0 <= j <= n`）。

二进制位的位置从右向左编号，从第 `0` 位开始。

返回可能得到的 **字典序最大** 的 `power` 数组。

**排列** 是数组中所有元素的一种重新排列。

**置位** 指的是数字在二进制表示中对应位的值为 1。

对于两个长度相同的数组，如果在它们不同的第一个下标处，数组 `a` 包含的元素大于数组 `b` 中的元素，则称数组 `a` 的 **字典序大于** 数组 `b`。

**示例 1：**

**输入：**nums = \[7,5\]

**输出：**\[0,0,0,0,0,0,0,0,0,0,0,0,2,1,2\]

**解释：**

选择 `perm = [7, 5]`。

- 两个元素的第 2 位都置位了，因此 `power[12] = 2`。
- 第一个元素的第 1 位置位了，但第二个元素没有，因此 `power[13] = 1`。
- 两个元素的第 0 位都置位了，因此 `power[14] = 2`。

第一个元素的所有更高位都未置位，因此其余项都为 0。

**示例 2：**

**输入：**nums = \[3,1,7\]

**输出：**\[0,0,0,0,0,0,0,0,0,0,0,0,1,2,3\]

**解释：**

选择 `perm = [7, 3, 1]`。

- 第一个元素的第 2 位置位了，但第二个元素没有，因此 `power[12] = 1`。
- 前两个元素的第 1 位都置位了，但第三个元素没有，因此 `power[13] = 2`。
- 所有三个元素的第 0 位都置位了，因此 `power[14] = 3`。

第一个元素的所有更高位都未置位，因此其余项都为 0。

**提示：**

- `1 <= nums.length <= 5 * 104`
- `0 <= nums[i] < 215`

## English Statement

You are given an integer array `nums` of length `n`. You may rearrange its elements to form any permutation `perm`.

Define an array `power` of length 15. For each `0 <= i < 15`, `power[i]` is the largest integer `j`, where `0 <= j <= n`, such that the first `j` elements of `perm` all have the `(14 - i)th` bit set.

Bit positions are indexed from right to left, starting with the `0th` bit.

Return the lexicographically largest possible `power` array.

**Example 1:**

**Input:** nums = \[7,5\]

**Output:** \[0,0,0,0,0,0,0,0,0,0,0,0,2,1,2\]

**Explanation:**

Choose `perm = [7, 5]`.

- Both elements have bit 2 set, so `power[12] = 2`.
- The first element has bit 1 set, but the second does not, so `power[13] = 1`.
- Both elements have bit 0 set, so `power[14] = 2`.

All higher bits are unset in the first element, so the remaining entries are 0.

**Example 2:**

**Input:** nums = \[3,1,7\]

**Output:** \[0,0,0,0,0,0,0,0,0,0,0,0,1,2,3\]

**Explanation:**

Choose `perm = [7, 3, 1]`.

- The first element has bit 2 set, but the second does not, so `power[12] = 1`.
- The first two elements have bit 1 set, but the third does not, so `power[13] = 2`.
- All three elements have bit 0 set, so `power[14] = 3`.

All higher bits are unset in the first element, so the remaining entries are 0.

**Constraints:**

- `1 <= nums.length <= 5 * 104`
- `0 <= nums[i] < 215`

## Hints

- Process bits from 14 down to 0, maximizing each entry without changing previously maximized entries. Maintain ordered groups of elements that can still be rearranged freely within each group. Initially, all elements belong to one group.
- For the current bit, scan the groups from the beginning. Pass over groups whose elements all have this bit set. At the first group containing an element without this bit set, split it into elements with the bit set followed by elements without it. Stop there and leave all later groups unchanged.
- The current entry of `power` equals the total size of the fully passed groups plus the number of elements with the bit set in the split group. Preserve the resulting group order for subsequent bits. This takes `O(15n)` time.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def largestPower(self, nums: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> largestPower(vector<int>& nums) {
        
    }
};
```
