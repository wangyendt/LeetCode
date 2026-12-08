---
id: "3265"
slug: "count-almost-equal-pairs-i"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","counting","enumeration","sorting"]
ac_rate: 43.48847139197267
likes: 6
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-almost-equal-pairs-i/"
leetcode_com_url: "https://leetcode.com/problems/count-almost-equal-pairs-i/"
---

# 3265. 统计近似相等数对 I / Count Almost Equal Pairs I

## 中文题目

给你一个正整数数组 `nums` 。

如果我们执行以下操作 **至多一次** 可以让两个整数 `x` 和 `y` 相等，那么我们称这个数对是 **近似相等** 的：

- 选择 `x` **或者** `y` 之一，将这个数字中的两个数位交换。

请你返回 `nums` 中，下标 `i` 和 `j` 满足 `i < j` 且 `nums[i]` 和 `nums[j]` **近似相等** 的数对数目。

**注意** ，执行操作后一个整数可以有前导 0 。

**示例 1：**

**输入：**nums = \[3,12,30,17,21\]

**输出：**2

**解释：**

近似相等数对包括：

- 3 和 30 。交换 30 中的数位 3 和 0 ，得到 3 。
- 12 和 21 。交换12 中的数位 1 和 2 ，得到 21 。

**示例 2：**

**输入：**nums = \[1,1,1,1,1\]

**输出：**10

**解释：**

数组中的任意两个元素都是近似相等的。

**示例 3：**

**输入：**nums = \[123,231\]

**输出：**0

**解释：**

我们无法通过交换 123 或者 231 中的两个数位得到另一个数。

**提示：**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 106`

## English Statement

You are given an array `nums` consisting of positive integers.

We call two integers `x` and `y` in this problem **almost equal** if both integers can become equal after performing the following operation **at most once**:

- Choose **either** `x` or `y` and swap any two digits within the chosen number.

Return the number of indices `i` and `j` in `nums` where `i < j` such that `nums[i]` and `nums[j]` are **almost equal**.

**Note** that it is allowed for an integer to have leading zeros after performing an operation.

**Example 1:**

**Input:** nums = \[3,12,30,17,21\]

**Output:** 2

**Explanation:**

The almost equal pairs of elements are:

- 3 and 30. By swapping 3 and 0 in 30, you get 3.
- 12 and 21. By swapping 1 and 2 in 12, you get 21.

**Example 2:**

**Input:** nums = \[1,1,1,1,1\]

**Output:** 10

**Explanation:**

Every two elements in the array are almost equal.

**Example 3:**

**Input:** nums = \[123,231\]

**Output:** 0

**Explanation:**

We cannot swap any two digits of 123 or 231 to reach the other.

**Constraints:**

- `2 <= nums.length <= 100`
- `1 <= nums[i] <= 106`

## Hints

- Since the constraint on the number of elements is small, you can check all pairs in the array.
- For each pair, perform an operation on one of the elements and check if it becomes equal to the other.

## Similar Questions

- [仅执行一次字符串交换能否使两个字符串相等](https://leetcode.cn/problems/check-if-one-string-swap-can-make-strings-equal/) (Easy)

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
