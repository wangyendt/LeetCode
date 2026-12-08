---
id: "2644"
slug: "find-the-maximum-divisibility-score"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 61.24045148785771
likes: 29
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-the-maximum-divisibility-score/"
leetcode_com_url: "https://leetcode.com/problems/find-the-maximum-divisibility-score/"
---

# 2644. 找出可整除性得分最大的整数 / Find the Maximum Divisibility Score

## 中文题目

给你两个整数数组 `nums` 和 `divisors` 。

`divisors[i]` 的 **可整除性得分** 等于满足 `nums[j]` 能被 `divisors[i]` 整除的下标 `j` 的数量。

返回 **可整除性得分** 最大的整数 `divisors[i]` 。如果有多个整数具有最大得分，则返回数值最小的一个。

**示例 1：**

**输入：**nums = \[2,9,15,50\], divisors = \[5,3,7,2\]

**输出：**2

**解释：**

`divisors[0]` 的可整除性分数为 2 因为 `nums[2]` 和 `nums[3]` 能被 5 整除。

`divisors[1]` 的可整除性分数为 2 因为 `nums[1]` 和 `nums[2]` 能被 3 整除。

`divisors[2]` 的可整除性分数为 0 因为 `nums` 中没有数字能被 7 整除。

`divisors[3]` 的可整除性分数为 2 因为 `nums[0]` 和 `nums[3]` 能够被 2 整除。

因为 `divisors[0]` 、`divisor[1]` 和 `divisors[3]` 有相同的可整除性分数，我们返回更小的那个 `divisors[3]`。

**示例 2：**

**输入：**nums = \[4,7,9,3,9\], divisors = \[5,2,3\]

**输出：**3

**解释：**

`divisors[0]` 的可整除性分数为 0 因为 `nums` 中没有数字能被 5 整除。

`divisors[1]` 的可整除性分数为 1 因为只有 `nums[0]` 能被 2 整除。

`divisors[2]` 的可整除性分数为 3 因为 `nums[2]` ，`nums[3]` 和 `nums[4]` 能被 3 整除。

**示例 3：**

**输入：**nums = \[20,14,21,10\], divisors = \[10,16,20\]

**输出：**10

**解释：**

`divisors[0]` 的可整除性分数为 2 因为 `nums[0]` 和 `nums[3]` 能被 10 整除。

`divisors[1]` 的可整除性分数为 0 因为 `nums` 中没有数字能被 16 整除。

`divisors[2]` 的可整除性分数为 1 因为 `nums[0]` 能被 20 整除。

因为 `divisors[0]` 的可整除性分数最大，我们返回 `divisors[0]`。

**提示：**

- `1 <= nums.length, divisors.length <= 1000`
- `1 <= nums[i], divisors[i] <= 109`

## English Statement

You are given two integer arrays `nums` and `divisors`.

The **divisibility score** of `divisors[i]` is the number of indices `j` such that `nums[j]` is divisible by `divisors[i]`.

Return the integer `divisors[i]` with the **maximum** divisibility score. If multiple integers have the maximum score, return the smallest one.

**Example 1:**

**Input:** nums = \[2,9,15,50\], divisors = \[5,3,7,2\]

**Output:** 2

**Explanation:**

The divisibility score of `divisors[0]` is 2 since `nums[2]` and `nums[3]` are divisible by 5.

The divisibility score of `divisors[1]` is 2 since `nums[1]` and `nums[2]` are divisible by 3.

The divisibility score of `divisors[2]` is 0 since none of the numbers in `nums` is divisible by 7.

The divisibility score of `divisors[3]` is 2 since `nums[0]` and `nums[3]` are divisible by 2.

As `divisors[0]`, `divisors[1]`, and `divisors[3]` have the same divisibility score, we return the smaller one which is `divisors[3]`.

**Example 2:**

**Input:** nums = \[4,7,9,3,9\], divisors = \[5,2,3\]

**Output:** 3

**Explanation:**

The divisibility score of `divisors[0]` is 0 since none of numbers in `nums` is divisible by 5.

The divisibility score of `divisors[1]` is 1 since only `nums[0]` is divisible by 2.

The divisibility score of `divisors[2]` is 3 since `nums[2]`, `nums[3]` and `nums[4]` are divisible by 3.

**Example 3:**

**Input:** nums = \[20,14,21,10\], divisors = \[10,16,20\]

**Output:** 10

**Explanation:**

The divisibility score of `divisors[0]` is 2 since `nums[0]` and `nums[3]` are divisible by 10.

The divisibility score of `divisors[1]` is 0 since none of the numbers in `nums` is divisible by 16.

The divisibility score of `divisors[2]` is 1 since `nums[0]` is divisible by 20.

**Constraints:**

- `1 <= nums.length, divisors.length <= 1000`
- `1 <= nums[i], divisors[i] <= 109`

## Hints

- Consider counting for each element in divisors the count of elements in nums divisible by it using bruteforce.
- After counting for each divisor, take the one with the maximum count. In case of a tie, take the minimum one of them.

## Similar Questions

- [可被 5 整除的二进制前缀](https://leetcode.cn/problems/binary-prefix-divisible-by-5/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maxDivScore(self, nums: List[int], divisors: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxDivScore(vector<int>& nums, vector<int>& divisors) {
        
    }
};
```
