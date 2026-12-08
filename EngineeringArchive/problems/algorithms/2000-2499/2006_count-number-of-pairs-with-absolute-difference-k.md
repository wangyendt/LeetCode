---
id: "2006"
slug: "count-number-of-pairs-with-absolute-difference-k"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","counting"]
ac_rate: 82.33241188666206
likes: 124
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-number-of-pairs-with-absolute-difference-k/"
leetcode_com_url: "https://leetcode.com/problems/count-number-of-pairs-with-absolute-difference-k/"
---

# 2006. 差的绝对值为 K 的数对数目 / Count Number of Pairs With Absolute Difference K

## 中文题目

给你一个整数数组 `nums` 和一个整数 `k` ，请你返回数对 `(i, j)` 的数目，满足 `i < j` 且 `|nums[i] - nums[j]| == k` 。

`|x|` 的值定义为：

- 如果 `x >= 0` ，那么值为 `x` 。
- 如果 `x < 0` ，那么值为 `-x` 。

**示例 1：**

```
输入：nums = [1,2,2,1], k = 1
输出：4
解释：差的绝对值为 1 的数对为：
- [1,2,2,1]
- [1,2,2,1]
- [1,2,2,1]
- [1,2,2,1]
```

**示例 2：**

```
输入：nums = [1,3], k = 3
输出：0
解释：没有任何数对差的绝对值为 3 。
```

**示例 3：**

```
输入：nums = [3,2,1,5,4], k = 2
输出：3
解释：差的绝对值为 2 的数对为：
- [3,2,1,5,4]
- [3,2,1,5,4]
- [3,2,1,5,4]
```

**提示：**

- `1 <= nums.length <= 200`
- `1 <= nums[i] <= 100`
- `1 <= k <= 99`

## English Statement

Given an integer array `nums` and an integer `k`, return *the number of pairs* `(i, j)` *where* `i < j` *such that* `|nums[i] - nums[j]| == k`.

The value of `|x|` is defined as:

- `x` if `x >= 0`.
- `-x` if `x < 0`.

**Example 1:**

```
Input: nums = [1,2,2,1], k = 1
Output: 4
Explanation: The pairs with an absolute difference of 1 are:
- [1,2,2,1]
- [1,2,2,1]
- [1,2,2,1]
- [1,2,2,1]
```

**Example 2:**

```
Input: nums = [1,3], k = 3
Output: 0
Explanation: There are no pairs with an absolute difference of 3.
```

**Example 3:**

```
Input: nums = [3,2,1,5,4], k = 2
Output: 3
Explanation: The pairs with an absolute difference of 2 are:
- [3,2,1,5,4]
- [3,2,1,5,4]
- [3,2,1,5,4]
```

**Constraints:**

- `1 <= nums.length <= 200`
- `1 <= nums[i] <= 100`
- `1 <= k <= 99`

## Hints

- Can we check every possible pair?
- Can we use a nested for loop to solve this problem?

## Similar Questions

- [两数之和](https://leetcode.cn/problems/two-sum/) (Easy)
- [数组中的 k-diff 数对](https://leetcode.cn/problems/k-diff-pairs-in-an-array/) (Medium)
- [找出和为指定值的下标对](https://leetcode.cn/problems/finding-pairs-with-a-certain-sum/) (Medium)
- [统计数组中相等且可以被整除的数对](https://leetcode.cn/problems/count-equal-and-divisible-pairs-in-an-array/) (Easy)
- [统计坏数对的数目](https://leetcode.cn/problems/count-number-of-bad-pairs/) (Medium)
- [统计公平数对的数目](https://leetcode.cn/problems/count-the-number-of-fair-pairs/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countKDifference(self, nums: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countKDifference(vector<int>& nums, int k) {
        
    }
};
```
