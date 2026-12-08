---
id: "992"
slug: "subarrays-with-k-different-integers"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","counting","sliding-window"]
ac_rate: 53.05421950153039
likes: 564
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/subarrays-with-k-different-integers/"
leetcode_com_url: "https://leetcode.com/problems/subarrays-with-k-different-integers/"
---

# 992. K 个不同整数的子数组 / Subarrays with K Different Integers

## 中文题目

给定一个正整数数组 `nums`和一个整数 `k`，返回 `nums` 中 「**好子数组」** 的数目。

如果 `nums` 的某个子数组中不同整数的个数恰好为 `k`，则称 `nums` 的这个连续、不一定不同的子数组为 **「****好子数组 」**。

- 例如，`[1,2,3,1,2]` 中有 `3` 个不同的整数：`1`，`2`，以及 `3`。

**子数组** 是数组的 **连续** 部分。

**示例 1：**

```
输入：nums = [1,2,1,2,3], k = 2
输出：7
解释：恰好由 2 个不同整数组成的子数组：[1,2], [2,1], [1,2], [2,3], [1,2,1], [2,1,2], [1,2,1,2].
```

**示例 2：**

```
输入：nums = [1,2,1,3,4], k = 3
输出：3
解释：恰好由 3 个不同整数组成的子数组：[1,2,1,3], [2,1,3], [1,3,4].
```

**提示：**

- `1 <= nums.length <= 2 * 104`
- `1 <= nums[i], k <= nums.length`

## English Statement

Given an integer array `nums` and an integer `k`, return *the number of **good subarrays** of* `nums`.

A **good array** is an array where the number of different integers in that array is exactly `k`.

- For example, `[1,2,3,1,2]` has `3` different integers: `1`, `2`, and `3`.

A **subarray** is a **contiguous** part of an array.

**Example 1:**

```
Input: nums = [1,2,1,2,3], k = 2
Output: 7
Explanation: Subarrays formed with exactly 2 different integers: [1,2], [2,1], [1,2], [2,3], [1,2,1], [2,1,2], [1,2,1,2]
```

**Example 2:**

```
Input: nums = [1,2,1,3,4], k = 3
Output: 3
Explanation: Subarrays formed with exactly 3 different integers: [1,2,1,3], [2,1,3], [1,3,4].
```

**Constraints:**

- `1 <= nums.length <= 2 * 104`
- `1 <= nums[i], k <= nums.length`

## Hints

- Try generating all possible subarrays and check for the number of unique integers. Increment the count accordingly.
- How about using a map to store the count of integers?
- Think about the Sliding Window and 2-pointer approach.

## Similar Questions

- [无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters/) (Medium)
- [至多包含两个不同字符的最长子串](https://leetcode.cn/problems/longest-substring-with-at-most-two-distinct-characters/) (Medium)
- [至多包含 K 个不同字符的最长子串](https://leetcode.cn/problems/longest-substring-with-at-most-k-distinct-characters/) (Medium)
- [统计字符串中的元音子字符串](https://leetcode.cn/problems/count-vowel-substrings-of-a-string/) (Easy)
- [分享 K 个糖果后独特口味的数量](https://leetcode.cn/problems/number-of-unique-flavors-after-sharing-k-candies/) (Medium)
- [含最多 K 个可整除元素的子数组](https://leetcode.cn/problems/k-divisible-elements-subarrays/) (Medium)
- [统计完全子数组的数目](https://leetcode.cn/problems/count-complete-subarrays-in-an-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def subarraysWithKDistinct(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int subarraysWithKDistinct(vector<int>& nums, int k) {
        
    }
};
```
