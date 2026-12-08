---
id: "LCP 01"
slug: "guess-numbers"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 84.37867941837199
likes: 175
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/guess-numbers/"
leetcode_com_url: "https://leetcode.com/problems/guess-numbers/"
---

# LCP 01. 猜数字 / Guess Numbers

## 中文题目

小A 和 小B 在玩猜数字。小B 每次从 1, 2, 3 中随机选择一个，小A 每次也从 1, 2, 3 中选择一个猜。他们一共进行三次这个游戏，请返回 小A 猜对了几次？

输入的`guess`数组为 小A 每次的猜测，`answer`数组为 小B 每次的选择。`guess`和`answer`的长度都等于3。

**示例 1：**

```
输入：guess = [1,2,3], answer = [1,2,3]
输出：3
解释：小A 每次都猜对了。
```

**示例 2：**

```
输入：guess = [2,2,3], answer = [3,2,1]
输出：1
解释：小A 只猜对了第二次。
```

**限制：**

1. `guess`的长度 = 3
2. `answer`的长度 = 3
3. `guess`的元素取值为 `{1, 2, 3}` 之一。
4. `answer`的元素取值为 `{1, 2, 3}` 之一。

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def game(self, guess: List[int], answer: List[int]) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int game(vector<int>& guess, vector<int>& answer) {

    }
};
```
