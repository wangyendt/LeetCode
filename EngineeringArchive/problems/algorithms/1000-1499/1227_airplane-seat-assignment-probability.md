---
id: "1227"
slug: "airplane-seat-assignment-probability"
difficulty: "Medium"
category: "Algorithms"
tags: ["brainteaser","math","dynamic-programming","probability-and-statistics"]
ac_rate: 70.22183913260446
likes: 185
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/airplane-seat-assignment-probability/"
leetcode_com_url: "https://leetcode.com/problems/airplane-seat-assignment-probability/"
---

# 1227. 飞机座位分配概率 / Airplane Seat Assignment Probability

## 中文题目

有 `n` 位乘客即将登机，飞机正好有 `n` 个座位。第一位乘客的票丢了，他随便选了一个座位坐下。

剩下的乘客将会：

- 如果他们自己的座位还空着，就坐到自己的座位上，
- 当他们自己的座位被占用时，随机选择其他座位

第 `n` 位乘客坐在自己的座位上的概率是多少？

**示例 1：**

```
输入：n = 1
输出：1.00000
解释：第一个人只会坐在自己的位置上。
```

**示例 2：**

```
输入: n = 2
输出: 0.50000
解释：在第一个人选好座位坐下后，第二个人坐在自己的座位上的概率是 0.5。
```

**提示：**

- `1 <= n <= 10^5`

## English Statement

`n` passengers board an airplane with exactly `n` seats. The first passenger has lost the ticket and picks a seat randomly. But after that, the rest of the passengers will:

- Take their own seat if it is still available, and
- Pick other seats randomly when they find their seat occupied

Return *the probability that the* `nth` *person gets his own seat*.

**Example 1:**

```
Input: n = 1
Output: 1.00000
Explanation: The first person can only get the first seat.
```

**Example 2:**

```
Input: n = 2
Output: 0.50000
Explanation: The second person has a probability of 0.5 to get the second seat (when first person gets the first seat).
```

**Constraints:**

- `1 <= n <= 105`

## Hints

- Let f(n) denote the probability of the n-th person getting correct seat in n-person case, then: f(1) = 1 (base case, trivial) f(2) = 1/2 (also trivial)
- Try to calculate f(3), f(4), and f(5) using the base cases. What is the value of them? f(i) for i >= 2 will also be 1/2.
- Try to proof why f(i) = 1/2 for i >= 2.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def nthPersonGetsNthSeat(self, n: int) -> float:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    double nthPersonGetsNthSeat(int n) {
        
    }
};
```
