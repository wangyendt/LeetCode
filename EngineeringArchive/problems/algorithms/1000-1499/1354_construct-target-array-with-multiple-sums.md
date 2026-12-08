---
id: "1354"
slug: "construct-target-array-with-multiple-sums"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","heap-priority-queue"]
ac_rate: 33.30152671755725
likes: 126
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/construct-target-array-with-multiple-sums/"
leetcode_com_url: "https://leetcode.com/problems/construct-target-array-with-multiple-sums/"
---

# 1354. 多次求和构造目标数组 / Construct Target Array With Multiple Sums

## 中文题目

给你一个整数数组 `target` 。一开始，你有一个数组 `A` ，它的所有元素均为 1 ，你可以执行以下操作：

- 令 `x` 为你数组里所有元素的和
- 选择满足 `0 <= i < target.size` 的任意下标 `i` ，并让 `A` 数组里下标为 `i` 处的值为 `x` 。
- 你可以重复该过程任意次

如果能从 `A` 开始构造出目标数组 `target` ，请你返回 True ，否则返回 False 。

**示例 1：**

```
输入：target = [9,3,5]
输出：true
解释：从 [1, 1, 1] 开始
[1, 1, 1], 和为 3 ，选择下标 1
[1, 3, 1], 和为 5， 选择下标 2
[1, 3, 5], 和为 9， 选择下标 0
[9, 3, 5] 完成
```

**示例 2：**

```
输入：target = [1,1,1,2]
输出：false
解释：不可能从 [1,1,1,1] 出发构造目标数组。
```

**示例 3：**

```
输入：target = [8,5]
输出：true
```

**提示：**

- `N == target.length`
- `1 <= target.length <= 5 * 10^4`
- `1 <= target[i] <= 10^9`

## English Statement

You are given an array `target` of n integers. From a starting array `arr` consisting of `n` 1's, you may perform the following procedure :

- let `x` be the sum of all elements currently in your array.
- choose index `i`, such that `0 <= i < n` and set the value of `arr` at index `i` to `x`.
- You may repeat this procedure as many times as needed.

Return `true` *if it is possible to construct the* `target` *array from* `arr`*, otherwise, return* `false`.

**Example 1:**

```
Input: target = [9,3,5]
Output: true
Explanation: Start with arr = [1, 1, 1] 
[1, 1, 1], sum = 3 choose index 1
[1, 3, 1], sum = 5 choose index 2
[1, 3, 5], sum = 9 choose index 0
[9, 3, 5] Done
```

**Example 2:**

```
Input: target = [1,1,1,2]
Output: false
Explanation: Impossible to create target array from [1,1,1,1].
```

**Example 3:**

```
Input: target = [8,5]
Output: true
```

**Constraints:**

- `n == target.length`
- `1 <= n <= 5 * 104`
- `1 <= target[i] <= 109`

## Hints

- Given that the sum is strictly increasing, the largest element in the target must be formed in the last step by adding the total sum in the previous step. Thus, we can simulate the process in a reversed way.
- Subtract the largest with the rest of the array, and put the new element into the array. Repeat until all elements become one

## Similar Questions

- [装满杯子需要的最短总时长](https://leetcode.cn/problems/minimum-amount-of-time-to-fill-cups/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def isPossible(self, target: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isPossible(vector<int>& target) {
        
    }
};
```
