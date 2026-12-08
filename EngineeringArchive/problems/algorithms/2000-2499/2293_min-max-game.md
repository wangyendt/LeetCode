---
id: "2293"
slug: "min-max-game"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","simulation"]
ac_rate: 72.65457507932425
likes: 67
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/min-max-game/"
leetcode_com_url: "https://leetcode.com/problems/min-max-game/"
---

# 2293. 极大极小游戏 / Min Max Game

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums` ，其长度是 `2` 的幂。

对 `nums` 执行下述算法：

1. 设 `n` 等于 `nums` 的长度，如果 `n == 1` ，**终止** 算法过程。否则，**创建** 一个新的整数数组 `newNums` ，新数组长度为 `n / 2` ，下标从 **0** 开始。
2. 对于满足 `0 <= i < n / 2` 的每个 **偶数** 下标 `i` ，将 `newNums[i]` **赋值** 为 `min(nums[2 * i], nums[2 * i + 1])` 。
3. 对于满足 `0 <= i < n / 2` 的每个 **奇数** 下标 `i` ，将 `newNums[i]` **赋值** 为 `max(nums[2 * i], nums[2 * i + 1])` 。
4. 用 `newNums` 替换 `nums` 。
5. 从步骤 1 开始 **重复** 整个过程。

执行算法后，返回 `nums` 中剩下的那个数字。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/04/13/example1drawio-1.png)

```
输入：nums = [1,3,5,2,4,8,2,2]
输出：1
解释：重复执行算法会得到下述数组。
第一轮：nums = [1,5,4,2]
第二轮：nums = [1,4]
第三轮：nums = [1]
1 是最后剩下的那个数字，返回 1 。
```

**示例 2：**

```
输入：nums = [3]
输出：3
解释：3 就是最后剩下的数字，返回 3 。
```

**提示：**

- `1 <= nums.length <= 1024`
- `1 <= nums[i] <= 109`
- `nums.length` 是 `2` 的幂

## English Statement

You are given a **0-indexed** integer array `nums` whose length is a power of `2`.

Apply the following algorithm on `nums`:

1. Let `n` be the length of `nums`. If `n == 1`, **end** the process. Otherwise, **create** a new **0-indexed** integer array `newNums` of length `n / 2`.
2. For every **even** index `i` where `0 <= i < n / 2`, **assign** the value of `newNums[i]` as `min(nums[2 * i], nums[2 * i + 1])`.
3. For every **odd** index `i` where `0 <= i < n / 2`, **assign** the value of `newNums[i]` as `max(nums[2 * i], nums[2 * i + 1])`.
4. **Replace** the array `nums` with `newNums`.
5. **Repeat** the entire process starting from step 1.

Return *the last number that remains in* `nums` *after applying the algorithm.*

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/04/13/example1drawio-1.png)

```
Input: nums = [1,3,5,2,4,8,2,2]
Output: 1
Explanation: The following arrays are the results of applying the algorithm repeatedly.
First: nums = [1,5,4,2]
Second: nums = [1,4]
Third: nums = [1]
1 is the last remaining number, so we return 1.
```

**Example 2:**

```
Input: nums = [3]
Output: 3
Explanation: 3 is already the last remaining number, so we return 3.
```

**Constraints:**

- `1 <= nums.length <= 1024`
- `1 <= nums[i] <= 109`
- `nums.length` is a power of `2`.

## Hints

- Simply simulate the algorithm.
- Note that the size of the array decreases exponentially, so the process will terminate after just O(log n) steps.

## Similar Questions

- [消除游戏](https://leetcode.cn/problems/elimination-game/) (Medium)
- [数组的三角和](https://leetcode.cn/problems/find-triangular-sum-of-an-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minMaxGame(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minMaxGame(vector<int>& nums) {
        
    }
};
```
