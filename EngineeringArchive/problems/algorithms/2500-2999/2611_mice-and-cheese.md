---
id: "2611"
slug: "mice-and-cheese"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting","heap-priority-queue"]
ac_rate: 58.69147113333567
likes: 119
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/mice-and-cheese/"
leetcode_com_url: "https://leetcode.com/problems/mice-and-cheese/"
---

# 2611. 老鼠和奶酪 / Mice and Cheese

## 中文题目

有两只老鼠和 `n` 块不同类型的奶酪，每块奶酪都只能被其中一只老鼠吃掉。

下标为 `i` 处的奶酪被吃掉的得分为：

- 如果第一只老鼠吃掉，则得分为 `reward1[i]` 。
- 如果第二只老鼠吃掉，则得分为 `reward2[i]` 。

给你一个正整数数组 `reward1` ，一个正整数数组 `reward2` ，和一个非负整数 `k` 。

请你返回第一只老鼠恰好吃掉 `k` 块奶酪的情况下，**最大** 得分为多少。

**示例 1：**

```
输入：reward1 = [1,1,3,4], reward2 = [4,4,1,1], k = 2
输出：15
解释：这个例子中，第一只老鼠吃掉第 2 和 3 块奶酪（下标从 0 开始），第二只老鼠吃掉第 0 和 1 块奶酪。
总得分为 4 + 4 + 3 + 4 = 15 。
15 是最高得分。
```

**示例 2：**

```
输入：reward1 = [1,1], reward2 = [1,1], k = 2
输出：2
解释：这个例子中，第一只老鼠吃掉第 0 和 1 块奶酪（下标从 0 开始），第二只老鼠不吃任何奶酪。
总得分为 1 + 1 = 2 。
2 是最高得分。
```

**提示：**

- `1 <= n == reward1.length == reward2.length <= 105`
- `1 <= reward1[i], reward2[i] <= 1000`
- `0 <= k <= n`

## English Statement

There are two mice and `n` different types of cheese, each type of cheese should be eaten by exactly one mouse.

A point of the cheese with index `i` (**0-indexed**) is:

- `reward1[i]` if the first mouse eats it.
- `reward2[i]` if the second mouse eats it.

You are given a positive integer array `reward1`, a positive integer array `reward2`, and a non-negative integer `k`.

Return ***the maximum** points the mice can achieve if the first mouse eats exactly* `k` *types of cheese.*

**Example 1:**

```
Input: reward1 = [1,1,3,4], reward2 = [4,4,1,1], k = 2
Output: 15
Explanation: In this example, the first mouse eats the 2nd (0-indexed) and the 3rd types of cheese, and the second mouse eats the 0th and the 1st types of cheese.
The total points are 4 + 4 + 3 + 4 = 15.
It can be proven that 15 is the maximum total points that the mice can achieve.
```

**Example 2:**

```
Input: reward1 = [1,1], reward2 = [1,1], k = 2
Output: 2
Explanation: In this example, the first mouse eats the 0th (0-indexed) and 1st types of cheese, and the second mouse does not eat any cheese.
The total points are 1 + 1 = 2.
It can be proven that 2 is the maximum total points that the mice can achieve.
```

**Constraints:**

- `1 <= n == reward1.length == reward2.length <= 105`
- `1 <= reward1[i], reward2[i] <= 1000`
- `0 <= k <= n`

## Hints

- The intended solution uses greedy approach.
- Imagine at first that the second mouse eats all the cheese, then we should choose k types of cheese with the maximum sum of - reward2\[i\] + reward1\[i\].

## Similar Questions

- [打家劫舍](https://leetcode.cn/problems/house-robber/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def miceAndCheese(self, reward1: List[int], reward2: List[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int miceAndCheese(vector<int>& reward1, vector<int>& reward2, int k) {
        
    }
};
```
