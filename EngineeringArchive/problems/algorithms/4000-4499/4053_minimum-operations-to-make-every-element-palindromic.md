---
id: "4053"
slug: "minimum-operations-to-make-every-element-palindromic"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search"]
ac_rate: 32.93149073801823
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-every-element-palindromic/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-every-element-palindromic/"
---

# 4053. 使每个元素变为回文数的最少操作次数 / Minimum Operations to Make Every Element Palindromic

## 中文题目

给你一个整数数组 `nums`。

一次 **操作** 中，你可以选择一个下标 `i`，并将 `nums[i]` 增加 2 或减少 2。

返回将 `nums` 中的每个元素都变为 **正回文整数** 所需的 **最少** 操作次数。不同元素可以变成不同的回文整数。

如果一个整数正着读和反着读都相同，则称其为 **回文整数** 。例如，121 是回文整数，而 123 不是。

**示例 1：**

**输入：** nums = \[10,12,14,16\]

**输出：** 9

**解释：**

一种最优操作方案如下：

- 将 `nums[0]` 减少 2 一次，使其从 10 变为 8。
- 将 `nums[1]` 减少 2 两次，使其从 12 变为 8。
- 将 `nums[2]` 减少 2 三次，使其从 14 变为 8。
- 将 `nums[3]` 增加 2 三次，使其从 16 变为 22。

经过 `1 + 2 + 3 + 3 = 9` 次操作后，`nums = [8, 8, 8, 22]`，其中每个元素都是正回文整数。

可以证明，少于 9 次操作无法做到这一点。

**示例 2：**

**输入：** nums = \[9,10,11,10\]

**输出：** 2

**解释：**

分别将 `nums[1]` 和 `nums[3]` 减少 2 一次。

经过 2 次操作后，`nums = [9, 8, 11, 8]`，其中每个元素都是正回文整数。

这两个元素各至少需要一次操作，因此最少操作次数为 2。

**示例 3：**

**输入：** nums = \[125\]

**输出：** 2

**解释：**

将 `nums[0]` 减少 2 两次，使其从 125 变为 121，而 121 是一个正回文整数。

如果只执行一次操作，125 会变为 123 或 127，而它们都不是回文整数。因此，最少操作次数为 2。

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

In one **operation**, you may choose an index `i` and either increment or decrement `nums[i]` by 2.

Return the **minimum** number of operations required to make every element in `nums` a **positive** palindrome. Different elements may be changed into different palindromic integers.

**Example 1:**

**Input:** nums = \[10,12,14,16\]

**Output:** 9

**Explanation:**

One optimal sequence of operations is:

- Decrement `nums[0]` by 2 once to change it from 10 to 8.
- Decrement `nums[1]` by 2 twice to change it from 12 to 8.
- Decrement `nums[2]` by 2 three times to change it from 14 to 8.
- Increment `nums[3]` by 2 three times to change it from 16 to 22.

After `1 + 2 + 3 + 3 = 9` operations, `nums = [8, 8, 8, 22]`, and every element is a positive palindromic integer.

It can be shown that fewer than 9 operations cannot achieve this.

**Example 2:**

**Input:** nums = \[9,10,11,10\]

**Output:** 2

**Explanation:**

Decrement `nums[1]` and `nums[3]` by 2 once each.

After 2 operations, `nums = [9, 8, 11, 8]`, and every element is a positive palindromic integer.

At least one operation is needed for each of these two elements, so the minimum number of operations is 2.

**Example 3:**

**Input:** nums = \[125\]

**Output:** 2

**Explanation:**

Decrement `nums[0]` by 2 twice to change it from 125 to 121, which is a positive palindromic integer.

A single operation would change it to 123 or 127, neither of which is palindromic. Thus, the minimum number of operations is 2.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Each operation preserves parity. Handle each element independently by finding its nearest positive palindrome of the same parity.
- Precompute all positive palindromes up to 2,000,000,002 by mirroring their first halves, and separate them into sorted lists by parity. Perform this precomputation **only once**, using global or static initialization, and reuse the lists across all test cases.
- Binary search the appropriate list for the closest candidates on either side of each element. Changing `x` into `p` costs `|x - p| / 2` operations.

## Similar Questions

- [使数组成为等数数组的最小代价](https://leetcode.cn/problems/minimum-cost-to-make-array-equalindromic/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minOperations(vector<int>& nums) {
        
    }
};
```
