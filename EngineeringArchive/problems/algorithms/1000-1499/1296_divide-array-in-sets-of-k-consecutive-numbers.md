---
id: "1296"
slug: "divide-array-in-sets-of-k-consecutive-numbers"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table","sorting"]
ac_rate: 50.864539990753585
likes: 114
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/divide-array-in-sets-of-k-consecutive-numbers/"
leetcode_com_url: "https://leetcode.com/problems/divide-array-in-sets-of-k-consecutive-numbers/"
---

# 1296. 划分数组为连续数字的集合 / Divide Array in Sets of K Consecutive Numbers

## 中文题目

给你一个整数数组 `nums` 和一个正整数 `k`，请你判断是否可以把这个数组划分成一些由 `k` 个连续数字组成的集合。  
 如果可以，请返回 `true`；否则，返回 `false`。

**示例 1：**

```
输入：nums = [1,2,3,3,4,4,5,6], k = 4
输出：true
解释：数组可以分成 [1,2,3,4] 和 [3,4,5,6]。
```

**示例 2：**

```
输入：nums = [3,2,1,2,3,4,3,4,5,9,10,11], k = 3
输出：true
解释：数组可以分成 [1,2,3] , [2,3,4] , [3,4,5] 和 [9,10,11]。
```

**示例 4：**

```
输入：nums = [1,2,3,4], k = 3
输出：false
解释：数组不能分成几个大小为 3 的子数组。
```

**提示：**

- `1 <= k <= nums.length <= 105`
- `1 <= nums[i] <= 109`

**注意：**此题目与 846 重复：[https://leetcode.cn/problems/hand-of-straights/](https://leetcode.cn/problems/hand-of-straights/)

## English Statement

Given an array of integers `nums` and a positive integer `k`, check whether it is possible to divide this array into sets of `k` consecutive numbers.

Return `true` *if it is possible*. Otherwise, return `false`.

**Example 1:**

```
Input: nums = [1,2,3,3,4,4,5,6], k = 4
Output: true
Explanation: Array can be divided into [1,2,3,4] and [3,4,5,6].
```

**Example 2:**

```
Input: nums = [3,2,1,2,3,4,3,4,5,9,10,11], k = 3
Output: true
Explanation: Array can be divided into [1,2,3] , [2,3,4] , [3,4,5] and [9,10,11].
```

**Example 3:**

```
Input: nums = [1,2,3,4], k = 3
Output: false
Explanation: Each array should be divided in subarrays of size 3.
```

**Constraints:**

- `1 <= k <= nums.length <= 105`
- `1 <= nums[i] <= 109`

**Note:** This question is the same as 846: [https://leetcode.com/problems/hand-of-straights/](https://leetcode.com/problems/hand-of-straights/)

## Hints

- If the smallest number in the possible-to-split array is V, then numbers V+1, V+2, ... V+k-1 must contain there as well.
- You can iteratively find k sets and remove them from array until it becomes empty.
- Failure to do so would mean that array is unsplittable.

## Similar Questions

- [分割数组为连续子序列](https://leetcode.cn/problems/split-array-into-consecutive-subsequences/) (Medium)
- [分组得分最高的所有下标](https://leetcode.cn/problems/all-divisions-with-the-highest-score-of-a-binary-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def isPossibleDivide(self, nums: list[int], k: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isPossibleDivide(vector<int>& nums, int k) {
        
    }
};
```
