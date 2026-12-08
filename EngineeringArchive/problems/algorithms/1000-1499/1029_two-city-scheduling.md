---
id: "1029"
slug: "two-city-scheduling"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hungarian-algorithm","sorting","successive-shortest-path-algorithm"]
ac_rate: 71.271805826056
likes: 353
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/two-city-scheduling/"
leetcode_com_url: "https://leetcode.com/problems/two-city-scheduling/"
---

# 1029. 两地调度 / Two City Scheduling

## 中文题目

公司计划面试 `2n` 人。给你一个数组 `costs` ，其中 `costs[i] = [aCosti, bCosti]` 。第 `i` 人飞往 `a` 市的费用为 `aCosti` ，飞往 `b` 市的费用为 `bCosti` 。

返回将每个人都飞到 `a` 、`b` 中某座城市的最低费用，要求每个城市都有 `n` 人抵达**。**

**示例 1：**

```
输入：costs = [[10,20],[30,200],[400,50],[30,20]]
输出：110
解释：
第一个人去 a 市，费用为 10。
第二个人去 a 市，费用为 30。
第三个人去 b 市，费用为 50。
第四个人去 b 市，费用为 20。

最低总费用为 10 + 30 + 50 + 20 = 110，每个城市都有一半的人在面试。
```

**示例 2：**

```
输入：costs = [[259,770],[448,54],[926,667],[184,139],[840,118],[577,469]]
输出：1859
```

**示例 3：**

```
输入：costs = [[515,563],[451,713],[537,709],[343,819],[855,779],[457,60],[650,359],[631,42]]
输出：3086
```

**提示：**

- `2 * n == costs.length`
- `2 <= costs.length <= 100`
- `costs.length` 为偶数
- `1 <= aCosti, bCosti <= 1000`

## English Statement

A company is planning to interview `2n` people. Given the array `costs` where `costs[i] = [aCosti, bCosti]`, the cost of flying the `ith` person to city `a` is `aCosti`, and the cost of flying the `ith` person to city `b` is `bCosti`.

Return *the minimum cost to fly every person to a city* such that exactly `n` people arrive in each city.

**Example 1:**

```
Input: costs = [[10,20],[30,200],[400,50],[30,20]]
Output: 110
Explanation: 
The first person goes to city A for a cost of 10.
The second person goes to city A for a cost of 30.
The third person goes to city B for a cost of 50.
The fourth person goes to city B for a cost of 20.

The total minimum cost is 10 + 30 + 50 + 20 = 110 to have half the people interviewing in each city.
```

**Example 2:**

```
Input: costs = [[259,770],[448,54],[926,667],[184,139],[840,118],[577,469]]
Output: 1859
```

**Example 3:**

```
Input: costs = [[515,563],[451,713],[537,709],[343,819],[855,779],[457,60],[650,359],[631,42]]
Output: 3086
```

**Constraints:**

- `2 * n == costs.length`
- `2 <= costs.length <= 100`
- `costs.length` is even.
- `1 <= aCosti, bCosti <= 1000`

## Hints

_No hints available._

## Similar Questions

- [重排数组以得到最大前缀分数](https://leetcode.cn/problems/rearrange-array-to-maximize-prefix-score/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def twoCitySchedCost(self, costs: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int twoCitySchedCost(vector<vector<int>>& costs) {
        
    }
};
```
