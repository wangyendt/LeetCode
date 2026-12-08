---
id: "2327"
slug: "number-of-people-aware-of-a-secret"
difficulty: "Medium"
category: "Algorithms"
tags: ["queue","dynamic-programming","simulation"]
ac_rate: 50.59890627323343
likes: 150
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-people-aware-of-a-secret/"
leetcode_com_url: "https://leetcode.com/problems/number-of-people-aware-of-a-secret/"
---

# 2327. 知道秘密的人数 / Number of People Aware of a Secret

## 中文题目

在第 `1` 天，有一个人发现了一个秘密。

给你一个整数 `delay` ，表示每个人会在发现秘密后的 `delay` 天之后，**每天** 给一个新的人 **分享** 秘密。同时给你一个整数 `forget` ，表示每个人在发现秘密 `forget` 天之后会 **忘记** 这个秘密。一个人 **不能** 在忘记秘密那一天及之后的日子里分享秘密。

给你一个整数 `n` ，请你返回在第 `n` 天结束时，知道秘密的人数。由于答案可能会很大，请你将结果对 `109 + 7` **取余** 后返回。

**示例 1：**

```
输入：n = 6, delay = 2, forget = 4
输出：5
解释：
第 1 天：假设第一个人叫 A 。（一个人知道秘密）
第 2 天：A 是唯一一个知道秘密的人。（一个人知道秘密）
第 3 天：A 把秘密分享给 B 。（两个人知道秘密）
第 4 天：A 把秘密分享给一个新的人 C 。（三个人知道秘密）
第 5 天：A 忘记了秘密，B 把秘密分享给一个新的人 D 。（三个人知道秘密）
第 6 天：B 把秘密分享给 E，C 把秘密分享给 F 。（五个人知道秘密）
```

**示例 2：**

```
输入：n = 4, delay = 1, forget = 3
输出：6
解释：
第 1 天：第一个知道秘密的人为 A 。（一个人知道秘密）
第 2 天：A 把秘密分享给 B 。（两个人知道秘密）
第 3 天：A 和 B 把秘密分享给 2 个新的人 C 和 D 。（四个人知道秘密）
第 4 天：A 忘记了秘密，B、C、D 分别分享给 3 个新的人。（六个人知道秘密）
```

**提示：**

- `2 <= n <= 1000`
- `1 <= delay < forget <= n`

## English Statement

On day `1`, one person discovers a secret.

You are given an integer `delay`, which means that each person will **share** the secret with a new person **every day**, starting from `delay` days after discovering the secret. You are also given an integer `forget`, which means that each person will **forget** the secret `forget` days after discovering it. A person **cannot** share the secret on the same day they forgot it, or on any day afterwards.

Given an integer `n`, return *the number of people who know the secret at the end of day* `n`. Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: n = 6, delay = 2, forget = 4
Output: 5
Explanation:
Day 1: Suppose the first person is named A. (1 person)
Day 2: A is the only person who knows the secret. (1 person)
Day 3: A shares the secret with a new person, B. (2 people)
Day 4: A shares the secret with a new person, C. (3 people)
Day 5: A forgets the secret, and B shares the secret with a new person, D. (3 people)
Day 6: B shares the secret with E, and C shares the secret with F. (5 people)
```

**Example 2:**

```
Input: n = 4, delay = 1, forget = 3
Output: 6
Explanation:
Day 1: The first person is named A. (1 person)
Day 2: A shares the secret with B. (2 people)
Day 3: A and B share the secret with 2 new people, C and D. (4 people)
Day 4: A forgets the secret. B, C, and D share the secret with 3 new people. (6 people)
```

**Constraints:**

- `2 <= n <= 1000`
- `1 <= delay < forget <= n`

## Hints

- Let dp\[i\]\[j\] be the number of people who have known the secret for exactly j + 1 days, at day i.
- If j > 0, dp\[i\]\[j\] = dp\[i – 1\]\[j – 1\].
- dp\[i\]\[0\] = sum(dp\[i – 1\]\[j\]) for j in \[delay – 1, forget – 2\].

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def peopleAwareOfSecret(self, n: int, delay: int, forget: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int peopleAwareOfSecret(int n, int delay, int forget) {
        
    }
};
```
