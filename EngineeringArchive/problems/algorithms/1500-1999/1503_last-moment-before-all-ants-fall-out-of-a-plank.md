---
id: "1503"
slug: "last-moment-before-all-ants-fall-out-of-a-plank"
difficulty: "Medium"
category: "Algorithms"
tags: ["brainteaser","array","simulation"]
ac_rate: 57.50733137829912
likes: 78
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/last-moment-before-all-ants-fall-out-of-a-plank/"
leetcode_com_url: "https://leetcode.com/problems/last-moment-before-all-ants-fall-out-of-a-plank/"
---

# 1503. 所有蚂蚁掉下来前的最后一刻 / Last Moment Before All Ants Fall Out of a Plank

## 中文题目

有一块木板，长度为 `n` 个 **单位** 。一些蚂蚁在木板上移动，每只蚂蚁都以 **每秒一个单位** 的速度移动。其中，一部分蚂蚁向 **左** 移动，其他蚂蚁向 **右** 移动。

当两只向 **不同** 方向移动的蚂蚁在某个点相遇时，它们会同时改变移动方向并继续移动。假设更改方向不会花费任何额外时间。

而当蚂蚁在某一时刻 `t` 到达木板的一端时，它立即从木板上掉下来。

给你一个整数 `n` 和两个整数数组 `left` 以及 `right` 。两个数组分别标识向左或者向右移动的蚂蚁在 `t = 0` 时的位置。请你返回最后一只蚂蚁从木板上掉下来的时刻。

**示例 1：**

![](https://assets.leetcode.com/uploads/2020/06/17/ants.jpg)

```
输入：n = 4, left = [4,3], right = [0,1]
输出：4
解释：如上图所示：
-下标 0 处的蚂蚁命名为 A 并向右移动。
-下标 1 处的蚂蚁命名为 B 并向右移动。
-下标 3 处的蚂蚁命名为 C 并向左移动。
-下标 4 处的蚂蚁命名为 D 并向左移动。
请注意，蚂蚁在木板上的最后时刻是 t = 4 秒，之后蚂蚁立即从木板上掉下来。（也就是说在 t = 4.0000000001 时，木板上没有蚂蚁）。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2020/06/17/ants2.jpg)

```
输入：n = 7, left = [], right = [0,1,2,3,4,5,6,7]
输出：7
解释：所有蚂蚁都向右移动，下标为 0 的蚂蚁需要 7 秒才能从木板上掉落。
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2020/06/17/ants3.jpg)

```
输入：n = 7, left = [0,1,2,3,4,5,6,7], right = []
输出：7
解释：所有蚂蚁都向左移动，下标为 7 的蚂蚁需要 7 秒才能从木板上掉落。
```

**提示：**

- `1 <= n <= 10^4`
- `0 <= left.length <= n + 1`
- `0 <= left[i] <= n`
- `0 <= right.length <= n + 1`
- `0 <= right[i] <= n`
- `1 <= left.length + right.length <= n + 1`
- `left` 和 `right` 中的所有值都是唯一的，并且每个值 **只能出现在二者之一** 中。

## English Statement

We have a wooden plank of the length `n` **units**. Some ants are walking on the plank, each ant moves with a speed of **1 unit per second**. Some of the ants move to the **left**, the other move to the **right**.

When two ants moving in two **different** directions meet at some point, they change their directions and continue moving again. Assume changing directions does not take any additional time.

When an ant reaches **one end** of the plank at a time `t`, it falls out of the plank immediately.

Given an integer `n` and two integer arrays `left` and `right`, the positions of the ants moving to the left and the right, return *the moment when the last ant(s) fall out of the plank*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/06/17/ants.jpg)

```
Input: n = 4, left = [4,3], right = [0,1]
Output: 4
Explanation: In the image above:
-The ant at index 0 is named A and going to the right.
-The ant at index 1 is named B and going to the right.
-The ant at index 3 is named C and going to the left.
-The ant at index 4 is named D and going to the left.
The last moment when an ant was on the plank is t = 4 seconds. After that, it falls immediately out of the plank. (i.e., We can say that at t = 4.0000000001, there are no ants on the plank).
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2020/06/17/ants2.jpg)

```
Input: n = 7, left = [], right = [0,1,2,3,4,5,6,7]
Output: 7
Explanation: All ants are going to the right, the ant at index 0 needs 7 seconds to fall.
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2020/06/17/ants3.jpg)

```
Input: n = 7, left = [0,1,2,3,4,5,6,7], right = []
Output: 7
Explanation: All ants are going to the left, the ant at index 7 needs 7 seconds to fall.
```

**Constraints:**

- `1 <= n <= 104`
- `0 <= left.length <= n + 1`
- `0 <= left[i] <= n`
- `0 <= right.length <= n + 1`
- `0 <= right[i] <= n`
- `1 <= left.length + right.length <= n + 1`
- All values of `left` and `right` are unique, and each value can appear **only in one** of the two arrays.

## Hints

- The ants change their way when they meet is equivalent to continue moving without changing their direction.
- Answer is the max distance for one ant to reach the end of the plank in the facing direction.

## Similar Questions

- [统计道路上的碰撞次数](https://leetcode.cn/problems/count-collisions-on-a-road/) (Medium)
- [移动机器人](https://leetcode.cn/problems/movement-of-robots/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def getLastMoment(self, n: int, left: list[int], right: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int getLastMoment(int n, vector<int>& left, vector<int>& right) {
        
    }
};
```
