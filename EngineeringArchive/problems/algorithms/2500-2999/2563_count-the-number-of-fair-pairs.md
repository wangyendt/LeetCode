---
id: "2563"
slug: "count-the-number-of-fair-pairs"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers","binary-search","sorting"]
ac_rate: 48.94578313253012
likes: 193
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-the-number-of-fair-pairs/"
leetcode_com_url: "https://leetcode.com/problems/count-the-number-of-fair-pairs/"
---

# 2563. 统计公平数对的数目 / Count the Number of Fair Pairs

## 中文题目

给你一个下标从 **0** 开始、长度为 `n` 的整数数组 `nums` ，和两个整数 `lower` 和 `upper` ，返回 **公平数对的数目** 。

如果 `(i, j)` 数对满足以下情况，则认为它是一个 **公平数对** ：

- `0 <= i < j < n`，且
- `lower <= nums[i] + nums[j] <= upper`

**示例 1：**

```
输入：nums = [0,1,7,4,4,5], lower = 3, upper = 6
输出：6
解释：共计 6 个公平数对：(0,3)、(0,4)、(0,5)、(1,3)、(1,4) 和 (1,5) 。
```

**示例 2：**

```
输入：nums = [1,7,9,2,5], lower = 11, upper = 11
输出：1
解释：只有单个公平数对：(2,3) 。
```

**提示：**

- `1 <= nums.length <= 105`
- `nums.length == n`
- `-109 <= nums[i] <= 109`
- `-109 <= lower <= upper <= 109`

## English Statement

Given a **0-indexed** integer array `nums` of size `n` and two integers `lower` and `upper`, return *the number of fair pairs*.

A pair `(i, j)` is **fair** if:

- `0 <= i < j < n`, and
- `lower <= nums[i] + nums[j] <= upper`

**Example 1:**

```
Input: nums = [0,1,7,4,4,5], lower = 3, upper = 6
Output: 6
Explanation: There are 6 fair pairs: (0,3), (0,4), (0,5), (1,3), (1,4), and (1,5).
```

**Example 2:**

```
Input: nums = [1,7,9,2,5], lower = 11, upper = 11
Output: 1
Explanation: There is a single fair pair: (2,3).
```

**Constraints:**

- `1 <= nums.length <= 105`
- `nums.length == n`
- `-109 <= nums[i] <= 109`
- `-109 <= lower <= upper <= 109`

## Hints

- Sort the array in ascending order.
- For each number in the array, keep track of the smallest and largest numbers in the array that can form a fair pair with this number.
- As you move to larger number, both boundaries move down.

## Similar Questions

- [区间和的个数](https://leetcode.cn/problems/count-of-range-sum/) (Hard)
- [找出和为指定值的下标对](https://leetcode.cn/problems/finding-pairs-with-a-certain-sum/) (Medium)
- [差的绝对值为 K 的数对数目](https://leetcode.cn/problems/count-number-of-pairs-with-absolute-difference-k/) (Easy)
- [统计和小于目标的下标对数目](https://leetcode.cn/problems/count-pairs-whose-sum-is-less-than-target/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long countFairPairs(vector<int>& nums, int lower, int upper) {
        
    }
};
```
