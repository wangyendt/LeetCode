---
id: "1509"
slug: "minimum-difference-between-largest-and-smallest-value-in-three-moves"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 58.94153180363341
likes: 80
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-difference-between-largest-and-smallest-value-in-three-moves/"
leetcode_com_url: "https://leetcode.com/problems/minimum-difference-between-largest-and-smallest-value-in-three-moves/"
---

# 1509. 三次操作后最大值与最小值的最小差 / Minimum Difference Between Largest and Smallest Value in Three Moves

## 中文题目

给你一个数组 `nums` 。

每次操作你可以选择 `nums` 中的任意一个元素并将它改成 **任意值** 。

在 **执行最多三次操作后** ，返回 `nums` 中最大值与最小值的最小差值。

**示例 1：**

```
输入：nums = [5,3,2,4]
输出：0
解释：我们最多可以走 3 步。
第一步，将 2 变为 3 。 nums 变成 [5,3,3,4] 。
第二步，将 4 改为 3 。 nums 变成 [5,3,3,3] 。
第三步，将 5 改为 3 。 nums 变成 [3,3,3,3] 。
执行 3 次移动后，最小值和最大值之间的差值为 3 - 3 = 0 。
```

**示例 2：**

```
输入：nums = [1,5,0,10,14]
输出：1
解释：我们最多可以走 3 步。
第一步，将 5 改为 0 。 nums变成 [1,0,0,10,14] 。
第二步，将 10 改为 0 。 nums变成 [1,0,0,0,14] 。
第三步，将 14 改为 1 。 nums变成 [1,0,0,0,1] 。
执行 3 步后，最小值和最大值之间的差值为 1 - 0 = 1 。
可以看出，没有办法可以在 3 步内使差值变为0。
```

**示例 3：**

```
输入：nums = [3,100,20]
输出：0
解释：我们最多可以走 3 步。
第一步，将 100 改为 7 。 nums 变成 [3,7,20] 。
第二步，将 20 改为 7 。 nums 变成 [3,7,7] 。
第三步，将 3 改为 7 。 nums 变成 [7,7,7] 。
执行 3 步后，最小值和最大值之间的差值是 7 - 7 = 0。
```

**提示：**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## English Statement

You are given an integer array `nums`.

In one move, you can choose one element of `nums` and change it to **any value**.

Return *the minimum difference between the largest and smallest value of `nums` **after performing at most three moves***.

**Example 1:**

```
Input: nums = [5,3,2,4]
Output: 0
Explanation: We can make at most 3 moves.
In the first move, change 2 to 3. nums becomes [5,3,3,4].
In the second move, change 4 to 3. nums becomes [5,3,3,3].
In the third move, change 5 to 3. nums becomes [3,3,3,3].
After performing 3 moves, the difference between the minimum and maximum is 3 - 3 = 0.
```

**Example 2:**

```
Input: nums = [1,5,0,10,14]
Output: 1
Explanation: We can make at most 3 moves.
In the first move, change 5 to 0. nums becomes [1,0,0,10,14].
In the second move, change 10 to 0. nums becomes [1,0,0,0,14].
In the third move, change 14 to 1. nums becomes [1,0,0,0,1].
After performing 3 moves, the difference between the minimum and maximum is 1 - 0 = 1.
It can be shown that there is no way to make the difference 0 in 3 moves.
```

**Example 3:**

```
Input: nums = [3,100,20]
Output: 0
Explanation: We can make at most 3 moves.
In the first move, change 100 to 7. nums becomes [3,7,20].
In the second move, change 20 to 7. nums becomes [3,7,7].
In the third move, change 3 to 7. nums becomes [7,7,7].
After performing 3 moves, the difference between the minimum and maximum is 7 - 7 = 0.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `-109 <= nums[i] <= 109`

## Hints

- The minimum difference possible is obtained by removing three elements between the three smallest and three largest values in the array.

## Similar Questions

- [最小化数对的最大差值](https://leetcode.cn/problems/minimize-the-maximum-difference-of-pairs/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minDifference(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minDifference(vector<int>& nums) {
        
    }
};
```
