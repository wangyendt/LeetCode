---
id: "2834"
slug: "find-the-minimum-possible-sum-of-a-beautiful-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","math"]
ac_rate: 35.574645795086674
likes: 62
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-minimum-possible-sum-of-a-beautiful-array/"
leetcode_com_url: "https://leetcode.com/problems/find-the-minimum-possible-sum-of-a-beautiful-array/"
---

# 2834. 找出美丽数组的最小和 / Find the Minimum Possible Sum of a Beautiful Array

## 中文题目

给你两个正整数：`n` 和 `target` 。

如果数组 `nums` 满足下述条件，则称其为 **美丽数组** 。

- `nums.length == n`.
- `nums` 由两两互不相同的正整数组成。
- 在范围 `[0, n-1]` 内，**不存在** 两个 **不同** 下标 `i` 和 `j` ，使得 `nums[i] + nums[j] == target` 。

返回符合条件的美丽数组所可能具备的 **最小** 和，并对结果进行取模 `109 + 7`。

**示例 1：**

```
输入：n = 2, target = 3
输出：4
解释：nums = [1,3] 是美丽数组。
- nums 的长度为 n = 2 。
- nums 由两两互不相同的正整数组成。
- 不存在两个不同下标 i 和 j ，使得 nums[i] + nums[j] == 3 。
可以证明 4 是符合条件的美丽数组所可能具备的最小和。
```

**示例 2：**

```
输入：n = 3, target = 3
输出：8
解释：
nums = [1,3,4] 是美丽数组。 
- nums 的长度为 n = 3 。 
- nums 由两两互不相同的正整数组成。 
- 不存在两个不同下标 i 和 j ，使得 nums[i] + nums[j] == 3 。
可以证明 8 是符合条件的美丽数组所可能具备的最小和。
```

**示例 3：**

```
输入：n = 1, target = 1
输出：1
解释：nums = [1] 是美丽数组。
```

**提示：**

- `1 <= n <= 109`
- `1 <= target <= 109`

## English Statement

You are given positive integers `n` and `target`.

An array `nums` is **beautiful** if it meets the following conditions:

- `nums.length == n`.
- `nums` consists of pairwise **distinct** **positive** integers.
- There doesn't exist two **distinct** indices, `i` and `j`, in the range `[0, n - 1]`, such that `nums[i] + nums[j] == target`.

Return *the **minimum** possible sum that a beautiful array could have modulo* `109 + 7`.

**Example 1:**

```
Input: n = 2, target = 3
Output: 4
Explanation: We can see that nums = [1,3] is beautiful.
- The array nums has length n = 2.
- The array nums consists of pairwise distinct positive integers.
- There doesn't exist two distinct indices, i and j, with nums[i] + nums[j] == 3.
It can be proven that 4 is the minimum possible sum that a beautiful array could have.
```

**Example 2:**

```
Input: n = 3, target = 3
Output: 8
Explanation: We can see that nums = [1,3,4] is beautiful.
- The array nums has length n = 3.
- The array nums consists of pairwise distinct positive integers.
- There doesn't exist two distinct indices, i and j, with nums[i] + nums[j] == 3.
It can be proven that 8 is the minimum possible sum that a beautiful array could have.
```

**Example 3:**

```
Input: n = 1, target = 1
Output: 1
Explanation: We can see, that nums = [1] is beautiful.
```

**Constraints:**

- `1 <= n <= 109`
- `1 <= target <= 109`

## Hints

- Greedily try to add the smallest possible number in the array `nums`, such that `nums` contains distinct positive integers, and there are no two indices `i` and `j` with `nums[i] + nums[j] == target`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumPossibleSum(self, n: int, target: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumPossibleSum(int n, int target) {
        
    }
};
```
