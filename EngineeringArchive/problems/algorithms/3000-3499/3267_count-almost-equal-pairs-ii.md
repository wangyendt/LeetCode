---
id: "3267"
slug: "count-almost-equal-pairs-ii"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","counting","enumeration","sorting"]
ac_rate: 43.2464881738504
likes: 16
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-almost-equal-pairs-ii/"
leetcode_com_url: "https://leetcode.com/problems/count-almost-equal-pairs-ii/"
---

# 3267. 统计近似相等数对 II / Count Almost Equal Pairs II

## 中文题目

**注意：**在这个问题中，操作次数增加为至多 **两次** 。

给你一个正整数数组 `nums` 。

如果我们执行以下操作 **至多两次** 可以让两个整数 `x` 和 `y` 相等，那么我们称这个数对是 **近似相等** 的：

- 选择 `x` **或者** `y` 之一，将这个数字中的两个数位交换。

请你返回 `nums` 中，下标 `i` 和 `j` 满足 `i < j` 且 `nums[i]` 和 `nums[j]` **近似相等** 的数对数目。

**注意** ，执行操作后得到的整数可以有前导 0 。

**示例 1：**

**输入：**nums = \[1023,2310,2130,213\]

**输出：**4

**解释：**

近似相等数对包括：

- 1023 和 2310 。交换 1023 中数位 1 和 2 ，然后交换数位 0 和 3 ，得到 2310 。
- 1023 和 213 。交换 1023 中数位 1 和 0 ，然后交换数位 1 和 2 ，得到 0213 ，也就是 213 。
- 2310 和 213 。交换 2310 中数位 2 和 0 ，然后交换数位 3 和 2 ，得到 0213 ，也就是 213 。
- 2310 和 2130 。交换 2310 中数位 3 和 1 ，得到 2130 。

**示例 2：**

**输入：**nums = \[1,10,100\]

**输出：**3

**解释：**

近似相等数对包括：

- 1 和 10 。交换 10 中数位 1 和 0 ，得到 01 ，也就是 1 。
- 1 和 100 。交换 100 中数位 1 和从左往右的第二个 0 ，得到 001 ，也就是 1 。
- 10 和 100 。交换 100 中数位 1 和从左往右的第一个 0 ，得到 010 ，也就是 10 。

**提示：**

- `2 <= nums.length <= 5000`
- `1 <= nums[i] < 107`

## English Statement

**Attention**: In this version, the number of operations that can be performed, has been increased to **twice**.

You are given an array `nums` consisting of positive integers.

We call two integers `x` and `y` **almost equal** if both integers can become equal after performing the following operation **at most twice**:

- Choose **either** `x` or `y` and swap any two digits within the chosen number.

Return the number of indices `i` and `j` in `nums` where `i < j` such that `nums[i]` and `nums[j]` are **almost equal**.

**Note** that it is allowed for an integer to have leading zeros after performing an operation.

**Example 1:**

**Input:** nums = \[1023,2310,2130,213\]

**Output:** 4

**Explanation:**

The almost equal pairs of elements are:

- 1023 and 2310. By swapping the digits 1 and 2, and then the digits 0 and 3 in 1023, you get 2310.
- 1023 and 213. By swapping the digits 1 and 0, and then the digits 1 and 2 in 1023, you get 0213, which is 213.
- 2310 and 213. By swapping the digits 2 and 0, and then the digits 3 and 2 in 2310, you get 0213, which is 213.
- 2310 and 2130. By swapping the digits 3 and 1 in 2310, you get 2130.

**Example 2:**

**Input:** nums = \[1,10,100\]

**Output:** 3

**Explanation:**

The almost equal pairs of elements are:

- 1 and 10. By swapping the digits 1 and 0 in 10, you get 01 which is 1.
- 1 and 100. By swapping the second 0 with the digit 1 in 100, you get 001, which is 1.
- 10 and 100. By swapping the first 0 with the digit 1 in 100, you get 010, which is 10.

**Constraints:**

- `2 <= nums.length <= 5000`
- `1 <= nums[i] < 107`

## Hints

- For each element, find all possible integers we can get by applying the operations.
- Store the frequencies of all the integers in a hashmap.

## Similar Questions

- [第一个几乎相等子字符串的下标](https://leetcode.cn/problems/find-the-occurrence-of-first-almost-equal-substring/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countPairs(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countPairs(vector<int>& nums) {
        
    }
};
```
