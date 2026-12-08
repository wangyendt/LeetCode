---
id: "808"
slug: "soup-servings"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","dynamic-programming","probability-and-statistics"]
ac_rate: 58.79788227966365
likes: 295
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/soup-servings/"
leetcode_com_url: "https://leetcode.com/problems/soup-servings/"
---

# 808. 分汤 / Soup Servings

## 中文题目

你有两种汤，**A** 和 **B**，每种初始为 `n` 毫升。在每一轮中，会随机选择以下四种操作中的一种，每种操作的概率为 `0.25`，且与之前的所有轮次 **无关**：

1. 从汤 A 取 100 毫升，从汤 B 取 0 毫升
2. 从汤 A 取 75 毫升，从汤 B 取 25 毫升
3. 从汤 A 取 50 毫升，从汤 B 取 50 毫升
4. 从汤 A 取 25 毫升，从汤 B 取 75 毫升

**注意：**

- 不存在从汤 A 取 `0` ml 和从汤 B 取 `100` ml 的操作。
- 汤 A 和 B 在每次操作中同时被取出。
- 如果一次操作要求你取出比剩余的汤更多的量，请取出该汤剩余的所有部分。

操作过程在任何回合中任一汤被取完后立即停止。

返回汤 A 在 B 前取完的概率，加上两种汤在 **同一回合** 取完概率的一半。返回值在正确答案 `10-5` 的范围内将被认为是正确的。

**示例 1:**

```
输入：n = 50
输出：0.62500
解释：
如果我们选择前两个操作，A 首先将变为空。
对于第三个操作，A 和 B 会同时变为空。
对于第四个操作，B 首先将变为空。
所以 A 变为空的总概率加上 A 和 B 同时变为空的概率的一半是 0.25 *(1 + 1 + 0.5 + 0)= 0.625。
```

**示例 2:**

```
输入：n = 100
输出：0.71875
解释：
如果我们选择第一个操作，A 首先将变为空。
如果我们选择第二个操作，A 将在执行操作 [1, 2, 3] 时变为空，然后 A 和 B 在执行操作 4 时同时变空。
如果我们选择第三个操作，A 将在执行操作 [1, 2] 时变为空，然后 A 和 B 在执行操作 3 时同时变空。
如果我们选择第四个操作，A 将在执行操作 1 时变为空，然后 A 和 B 在执行操作 2 时同时变空。
所以 A 变为空的总概率加上 A 和 B 同时变为空的概率的一半是 0.71875。
```

**提示:**

- `0 <= n <= 109`

## English Statement

You have two soups, **A** and **B**, each starting with `n` mL. On every turn, one of the following four serving operations is chosen *at random*, each with probability `0.25` **independent** of all previous turns:

- pour 100 mL from type A and 0 mL from type B
- pour 75 mL from type A and 25 mL from type B
- pour 50 mL from type A and 50 mL from type B
- pour 25 mL from type A and 75 mL from type B

**Note:**

- There is no operation that pours 0 mL from A and 100 mL from B.
- The amounts from A and B are poured *simultaneously* during the turn.
- If an operation asks you to pour **more than** you have left of a soup, pour all that remains of that soup.

The process stops immediately after any turn in which *one of the soups* is used up.

Return the probability that A is used up *before* B, plus half the probability that both soups are used up in the **same turn**. Answers within `10-5` of the actual answer will be accepted.

**Example 1:**

```
Input: n = 50
Output: 0.62500
Explanation: 
If we perform either of the first two serving operations, soup A will become empty first.
If we perform the third operation, A and B will become empty at the same time.
If we perform the fourth operation, B will become empty first.
So the total probability of A becoming empty first plus half the probability that A and B become empty at the same time, is 0.25 * (1 + 1 + 0.5 + 0) = 0.625.
```

**Example 2:**

```
Input: n = 100
Output: 0.71875
Explanation: 
If we perform the first serving operation, soup A will become empty first.
If we perform the second serving operations, A will become empty on performing operation [1, 2, 3], and both A and B become empty on performing operation 4.
If we perform the third operation, A will become empty on performing operation [1, 2], and both A and B become empty on performing operation 3.
If we perform the fourth operation, A will become empty on performing operation 1, and both A and B become empty on performing operation 2.
So the total probability of A becoming empty first plus half the probability that A and B become empty at the same time, is 0.71875.
```

**Constraints:**

- `0 <= n <= 109`

## Hints

- For large `n`, the answer approaches a constant value.
- Which soup is more likely to deplete first if we are allowed to perform many operations without bias?

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def soupServings(self, n: int) -> float:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    double soupServings(int n) {
        
    }
};
```
