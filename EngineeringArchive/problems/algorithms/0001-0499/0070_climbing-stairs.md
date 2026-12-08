---
id: "70"
slug: "climbing-stairs"
difficulty: "Easy"
category: "Algorithms"
tags: ["memoization","math","dynamic-programming"]
ac_rate: 55.93833166002028
likes: 4160
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/climbing-stairs/"
leetcode_com_url: "https://leetcode.com/problems/climbing-stairs/"
---

# 70. 爬楼梯 / Climbing Stairs

## 中文题目

假设你正在爬楼梯。需要 `n` 阶你才能到达楼顶。

每次你可以爬 `1` 或 `2` 个台阶。你有多少种不同的方法可以爬到楼顶呢？

**示例 1：**

```
输入：n = 2
输出：2
解释：有两种方法可以爬到楼顶。
1. 1 阶 + 1 阶
2. 2 阶
```

**示例 2：**

```
输入：n = 3
输出：3
解释：有三种方法可以爬到楼顶。
1. 1 阶 + 1 阶 + 1 阶
2. 1 阶 + 2 阶
3. 2 阶 + 1 阶
```

**提示：**

- `1 <= n <= 45`

## English Statement

You are climbing a staircase. It takes `n` steps to reach the top.

Each time you can either climb `1` or `2` steps. In how many distinct ways can you climb to the top?

**Example 1:**

```
Input: n = 2
Output: 2
Explanation: There are two ways to climb to the top.
1. 1 step + 1 step
2. 2 steps
```

**Example 2:**

```
Input: n = 3
Output: 3
Explanation: There are three ways to climb to the top.
1. 1 step + 1 step + 1 step
2. 1 step + 2 steps
3. 2 steps + 1 step
```

**Constraints:**

- `1 <= n <= 45`

## Hints

- To reach nth step, what could have been your previous steps? (Think about the step sizes)

## Similar Questions

- [使用最小花费爬楼梯](https://leetcode.cn/problems/min-cost-climbing-stairs/) (Easy)
- [斐波那契数](https://leetcode.cn/problems/fibonacci-number/) (Easy)
- [第 N 个泰波那契数](https://leetcode.cn/problems/n-th-tribonacci-number/) (Easy)
- [完成所有任务需要的最少轮数](https://leetcode.cn/problems/minimum-rounds-to-complete-all-tasks/) (Medium)
- [统计放置房子的方式数](https://leetcode.cn/problems/count-number-of-ways-to-place-houses/) (Medium)
- [恰好移动 k 步到达某一位置的方法数目](https://leetcode.cn/problems/number-of-ways-to-reach-a-position-after-exactly-k-steps/) (Medium)
- [统计构造好字符串的方案数](https://leetcode.cn/problems/count-ways-to-build-good-strings/) (Medium)
- [青蛙过河 II](https://leetcode.cn/problems/frog-jump-ii/) (Medium)
- [到达第 K 级台阶的方案数](https://leetcode.cn/problems/find-number-of-ways-to-reach-the-k-th-stair/) (Hard)
- [达到总和的方法数量](https://leetcode.cn/problems/the-number-of-ways-to-make-the-sum/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def climbStairs(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int climbStairs(int n) {
        
    }
};
```
