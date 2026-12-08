---
id: "1802"
slug: "maximum-value-at-a-given-index-in-a-bounded-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","math","binary-search"]
ac_rate: 37.805734417215156
likes: 251
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-value-at-a-given-index-in-a-bounded-array/"
leetcode_com_url: "https://leetcode.com/problems/maximum-value-at-a-given-index-in-a-bounded-array/"
---

# 1802. 有界数组中指定下标处的最大值 / Maximum Value at a Given Index in a Bounded Array

## 中文题目

给你三个正整数 `n`、`index` 和 `maxSum` 。你需要构造一个同时满足下述所有条件的数组 `nums`（下标 **从 0 开始** 计数）：

- `nums.length == n`
- `nums[i]` 是 **正整数** ，其中 `0 <= i < n`
- `abs(nums[i] - nums[i+1]) <= 1` ，其中 `0 <= i < n-1`
- `nums` 中所有元素之和不超过 `maxSum`
- `nums[index]` 的值被 **最大化**

返回你所构造的数组中的 `nums[index]` 。

注意：`abs(x)` 等于 `x` 的前提是 `x >= 0` ；否则，`abs(x)` 等于 `-x` 。

**示例 1：**

```
输入：n = 4, index = 2,  maxSum = 6
输出：2
解释：数组 [1,1,2,1] 和 [1,2,2,1] 满足所有条件。不存在其他在指定下标处具有更大值的有效数组。
```

**示例 2：**

```
输入：n = 6, index = 1,  maxSum = 10
输出：3
```

**提示：**

- `1 <= n <= maxSum <= 109`
- `0 <= index < n`

## English Statement

You are given three positive integers: `n`, `index`, and `maxSum`. You want to construct an array `nums` (**0-indexed**) that satisfies the following conditions:

- `nums.length == n`
- `nums[i]` is a **positive** integer where `0 <= i < n`.
- `abs(nums[i] - nums[i+1]) <= 1` where `0 <= i < n-1`.
- The sum of all the elements of `nums` does not exceed `maxSum`.
- `nums[index]` is **maximized**.

Return `nums[index]` *of the constructed array*.

Note that `abs(x)` equals `x` if `x >= 0`, and `-x` otherwise.

**Example 1:**

```
Input: n = 4, index = 2,  maxSum = 6
Output: 2
Explanation: nums = [1,2,2,1] is one array that satisfies all the conditions.
There are no arrays that satisfy all the conditions and have nums[2] == 3, so 2 is the maximum nums[2].
```

**Example 2:**

```
Input: n = 6, index = 1,  maxSum = 10
Output: 3
```

**Constraints:**

- `1 <= n <= maxSum <= 109`
- `0 <= index < n`

## Hints

- What if the problem was instead determining if you could generate a valid array with nums\[index\] == target?
- To generate the array, set nums\[index\] to target, nums\[index-i\] to target-i, and nums\[index+i\] to target-i. Then, this will give the minimum possible sum, so check if the sum is less than or equal to maxSum.
- n is too large to actually generate the array, so you can use the formula 1 + 2 + ... + n = n \* (n+1) / 2 to quickly find the sum of nums\[0...index\] and nums\[index...n-1\].
- Binary search for the target. If it is possible, then move the lower bound up. Otherwise, move the upper bound down.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxValue(self, n: int, index: int, maxSum: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxValue(int n, int index, int maxSum) {
        
    }
};
```
