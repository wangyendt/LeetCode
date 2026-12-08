---
id: "2364"
slug: "count-number-of-bad-pairs"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","math","counting"]
ac_rate: 57.654992086974474
likes: 116
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-number-of-bad-pairs/"
leetcode_com_url: "https://leetcode.com/problems/count-number-of-bad-pairs/"
---

# 2364. 统计坏数对的数目 / Count Number of Bad Pairs

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` 。如果 `i < j` 且 `j - i != nums[j] - nums[i]` ，那么我们称 `(i, j)` 是一个 **坏****数对** 。

请你返回 `nums` 中 **坏数对** 的总数目。

**示例 1：**

```
输入：nums = [4,1,3,3]
输出：5
解释：数对 (0, 1) 是坏数对，因为 1 - 0 != 1 - 4 。
数对 (0, 2) 是坏数对，因为 2 - 0 != 3 - 4, 2 != -1 。
数对 (0, 3) 是坏数对，因为 3 - 0 != 3 - 4, 3 != -1 。
数对 (1, 2) 是坏数对，因为 2 - 1 != 3 - 1, 1 != 2 。
数对 (2, 3) 是坏数对，因为 3 - 2 != 3 - 3, 1 != 0 。
总共有 5 个坏数对，所以我们返回 5 。
```

**示例 2：**

```
输入：nums = [1,2,3,4,5]
输出：0
解释：没有坏数对。
```

**提示：**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## English Statement

You are given a **0-indexed** integer array `nums`. A pair of indices `(i, j)` is a **bad pair** if `i < j` and `j - i != nums[j] - nums[i]`.

Return *the total number of **bad pairs** in* `nums`.

**Example 1:**

```
Input: nums = [4,1,3,3]
Output: 5
Explanation: The pair (0, 1) is a bad pair since 1 - 0 != 1 - 4.
The pair (0, 2) is a bad pair since 2 - 0 != 3 - 4, 2 != -1.
The pair (0, 3) is a bad pair since 3 - 0 != 3 - 4, 3 != -1.
The pair (1, 2) is a bad pair since 2 - 1 != 3 - 1, 1 != 2.
The pair (2, 3) is a bad pair since 3 - 2 != 3 - 3, 1 != 0.
There are a total of 5 bad pairs, so we return 5.
```

**Example 2:**

```
Input: nums = [1,2,3,4,5]
Output: 0
Explanation: There are no bad pairs.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Would it be easier to count the number of pairs that are not bad pairs?
- Notice that (j - i != nums\[j\] - nums\[i\]) is the same as (nums\[i\] - i != nums\[j\] - j).
- Keep a counter of nums\[i\] - i. To be efficient, use a HashMap.

## Similar Questions

- [数组中的 k-diff 数对](https://leetcode.cn/problems/k-diff-pairs-in-an-array/) (Medium)
- [和可被 K 整除的子数组](https://leetcode.cn/problems/subarray-sums-divisible-by-k/) (Medium)
- [统计一个数组中好对子的数目](https://leetcode.cn/problems/count-nice-pairs-in-an-array/) (Medium)
- [差的绝对值为 K 的数对数目](https://leetcode.cn/problems/count-number-of-pairs-with-absolute-difference-k/) (Easy)
- [统计数组中相等且可以被整除的数对](https://leetcode.cn/problems/count-equal-and-divisible-pairs-in-an-array/) (Easy)
- [满足不等式的数对数目](https://leetcode.cn/problems/number-of-pairs-satisfying-inequality/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countBadPairs(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countBadPairs(vector<int>& nums) {
        
    }
};
```
