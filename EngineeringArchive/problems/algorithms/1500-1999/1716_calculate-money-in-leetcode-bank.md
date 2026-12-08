---
id: "1716"
slug: "calculate-money-in-leetcode-bank"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 71.49552371379818
likes: 107
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/calculate-money-in-leetcode-bank/"
leetcode_com_url: "https://leetcode.com/problems/calculate-money-in-leetcode-bank/"
---

# 1716. 计算力扣银行的钱 / Calculate Money in Leetcode Bank

## 中文题目

Hercy 想要为购买第一辆车存钱。他 **每天** 都往力扣银行里存钱。

最开始，他在周一的时候存入 `1` 块钱。从周二到周日，他每天都比前一天多存入 `1` 块钱。在接下来每一个周一，他都会比 **前一个周一** 多存入 `1` 块钱。

给你 `n` ，请你返回在第 `n` 天结束的时候他在力扣银行总共存了多少块钱。

**示例 1：**

```
输入：n = 4
输出：10
解释：第 4 天后，总额为 1 + 2 + 3 + 4 = 10 。
```

**示例 2：**

```
输入：n = 10
输出：37
解释：第 10 天后，总额为 (1 + 2 + 3 + 4 + 5 + 6 + 7) + (2 + 3 + 4) = 37 。注意到第二个星期一，Hercy 存入 2 块钱。
```

**示例 3：**

```
输入：n = 20
输出：96
解释：第 20 天后，总额为 (1 + 2 + 3 + 4 + 5 + 6 + 7) + (2 + 3 + 4 + 5 + 6 + 7 + 8) + (3 + 4 + 5 + 6 + 7 + 8) = 96 。
```

**提示：**

- `1 <= n <= 1000`

## English Statement

Hercy wants to save money for his first car. He puts money in the Leetcode bank **every day**.

He starts by putting in `$1` on Monday, the first day. Every day from Tuesday to Sunday, he will put in `$1` more than the day before. On every subsequent Monday, he will put in `$1` more than the **previous Monday**.

Given `n`, return *the total amount of money he will have in the Leetcode bank at the end of the* `nth` *day.*

**Example 1:**

```
Input: n = 4
Output: 10
Explanation: After the 4th day, the total is 1 + 2 + 3 + 4 = 10.
```

**Example 2:**

```
Input: n = 10
Output: 37
Explanation: After the 10th day, the total is (1 + 2 + 3 + 4 + 5 + 6 + 7) + (2 + 3 + 4) = 37. Notice that on the 2nd Monday, Hercy only puts in $2.
```

**Example 3:**

```
Input: n = 20
Output: 96
Explanation: After the 20th day, the total is (1 + 2 + 3 + 4 + 5 + 6 + 7) + (2 + 3 + 4 + 5 + 6 + 7 + 8) + (3 + 4 + 5 + 6 + 7 + 8) = 96.
```

**Constraints:**

- `1 <= n <= 1000`

## Hints

- Simulate the process by keeping track of how much money Hercy is putting in and which day of the week it is, and use this information to deduce how much money Hercy will put in the next day.

## Similar Questions

- [将钱分给最多的儿童](https://leetcode.cn/problems/distribute-money-to-maximum-children/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def totalMoney(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int totalMoney(int n) {
        
    }
};
```
