---
id: "2059"
slug: "minimum-operations-to-convert-number"
difficulty: "Medium"
category: "Algorithms"
tags: ["breadth-first-search","array"]
ac_rate: 51.27064121809993
likes: 61
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-convert-number/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-convert-number/"
---

# 2059. 转化数字的最小运算数 / Minimum Operations to Convert Number

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` ，该数组由 **互不相同** 的数字组成。另给你两个整数 `start` 和 `goal` 。

整数 `x` 的值最开始设为 `start` ，你打算执行一些运算使 `x` 转化为 `goal` 。你可以对数字 `x` 重复执行下述运算：

如果 `0 <= x <= 1000` ，那么，对于数组中的任一下标 `i`（`0 <= i < nums.length`），可以将 `x` 设为下述任一值：

- `x + nums[i]`
- `x - nums[i]`
- `x ^ nums[i]`（按位异或 XOR）

注意，你可以按任意顺序使用每个 `nums[i]` 任意次。使 `x` 越过 `0 <= x <= 1000` 范围的运算同样可以生效，但该该运算执行后将不能执行其他运算。

返回将 `x = start` 转化为 `goal` 的最小操作数；如果无法完成转化，则返回 `-1` 。

**示例 1：**

```
输入：nums = [2,4,12], start = 2, goal = 12
输出：2
解释：
可以按 2 → 14 → 12 的转化路径进行，只需执行下述 2 次运算：
- 2 + 12 = 14
- 14 - 2 = 12
```

**示例 2：**

```
输入：nums = [3,5,7], start = 0, goal = -4
输出：2
解释：
可以按 0 → 3 → -4 的转化路径进行，只需执行下述 2 次运算：
- 0 + 3 = 3
- 3 - 7 = -4
注意，最后一步运算使 x 超过范围 0 <= x <= 1000 ，但该运算仍然可以生效。
```

**示例 3：**

```
输入：nums = [2,8,16], start = 0, goal = 1
输出：-1
解释：
无法将 0 转化为 1
```

**提示：**

- `1 <= nums.length <= 1000`
- `-109 <= nums[i], goal <= 109`
- `0 <= start <= 1000`
- `start != goal`
- `nums` 中的所有整数互不相同

## English Statement

You are given a **0-indexed** integer array `nums` containing **distinct** numbers, an integer `start`, and an integer `goal`. There is an integer `x` that is initially set to `start`, and you want to perform operations on `x` such that it is converted to `goal`. You can perform the following operation repeatedly on the number `x`:

If `0 <= x <= 1000`, then for any index `i` in the array (`0 <= i < nums.length`), you can set `x` to any of the following:

- `x + nums[i]`
- `x - nums[i]`
- `x ^ nums[i]` (bitwise-XOR)

Note that you can use each `nums[i]` any number of times in any order. Operations that set `x` to be out of the range `0 <= x <= 1000` are valid, but no more operations can be done afterward.

Return *the **minimum** number of operations needed to convert* `x = start` *into* `goal`*, and* `-1` *if it is not possible*.

**Example 1:**

```
Input: nums = [2,4,12], start = 2, goal = 12
Output: 2
Explanation: We can go from 2 → 14 → 12 with the following 2 operations.
- 2 + 12 = 14
- 14 - 2 = 12
```

**Example 2:**

```
Input: nums = [3,5,7], start = 0, goal = -4
Output: 2
Explanation: We can go from 0 → 3 → -4 with the following 2 operations. 
- 0 + 3 = 3
- 3 - 7 = -4
Note that the last operation sets x out of the range 0 <= x <= 1000, which is valid.
```

**Example 3:**

```
Input: nums = [2,8,16], start = 0, goal = 1
Output: -1
Explanation: There is no way to convert 0 into 1.
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `-109 <= nums[i], goal <= 109`
- `0 <= start <= 1000`
- `start != goal`
- All the integers in `nums` are distinct.

## Hints

- Once x drops below 0 or goes above 1000, is it possible to continue performing operations on x?
- How can you use BFS to find the minimum operations?

## Similar Questions

- [将 x 减到 0 的最小操作数](https://leetcode.cn/problems/minimum-operations-to-reduce-x-to-zero/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minimumOperations(self, nums: List[int], start: int, goal: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumOperations(vector<int>& nums, int start, int goal) {
        
    }
};
```
