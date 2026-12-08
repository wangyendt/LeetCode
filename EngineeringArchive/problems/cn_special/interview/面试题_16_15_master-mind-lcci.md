---
id: "面试题 16.15"
slug: "master-mind-lcci"
difficulty: "Easy"
category: "LCCI"
tags: ["hash-table","string","counting"]
ac_rate: 45.47428330522766
likes: 60
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/master-mind-lcci/"
leetcode_com_url: "https://leetcode.com/problems/master-mind-lcci/"
---

# 面试题 16.15. 珠玑妙算 / Master Mind LCCI

## 中文题目

珠玑妙算游戏（the game of master mind）的玩法如下。

计算机有4个槽，每个槽放一个球，颜色可能是红色（R）、黄色（Y）、绿色（G）或蓝色（B）。例如，计算机可能有RGGB 4种（槽1为红色，槽2、3为绿色，槽4为蓝色）。作为用户，你试图猜出颜色组合。打个比方，你可能会猜YRGB。要是猜对某个槽的颜色，则算一次“猜中”；要是只猜对颜色但槽位猜错了，则算一次“伪猜中”。注意，“猜中”不能算入“伪猜中”。

给定一种颜色组合`solution`和一个猜测`guess`，编写一个方法，返回猜中和伪猜中的次数`answer`，其中`answer[0]`为猜中的次数，`answer[1]`为伪猜中的次数。

**示例：**

```
输入： solution="RGBY",guess="GGRR"
输出： [1,1]
解释： 猜中1次，伪猜中1次。
```

**提示：**

- `len(solution) = len(guess) = 4`
- `solution`和`guess`仅包含`"R"`,`"G"`,`"B"`,`"Y"`这4种字符

## English Statement

The Game of Master Mind is played as follows:

The computer has four slots, and each slot will contain a ball that is red (R). yellow (Y). green (G) or blue (B). For example, the computer might have RGGB (Slot #1 is red, Slots #2 and #3 are green, Slot #4 is blue).

You, the user, are trying to guess the solution. You might, for example, guess YRGB.

When you guess the correct color for the correct slot, you get a "hit:' If you guess a color that exists but is in the wrong slot, you get a "pseudo-hit:' Note that a slot that is a hit can never count as a pseudo-hit.

For example, if the actual solution is RGBY and you guess GGRR, you have one hit and one pseudo-hit. Write a method that, given a guess and a solution, returns the number of hits and pseudo-hits.

Given a sequence of colors `solution`, and a `guess`, write a method that return the number of hits and pseudo-hit `answer`, where `answer[0]` is the number of hits and `answer[1]` is the number of pseudo-hit.

**Example:**

```
Input:  solution="RGBY",guess="GGRR"
Output:  [1,1]
Explanation:  hit once, pseudo-hit once.
```

**Note:**

- `len(solution) = len(guess) = 4`
- There are only `"R"`,`"G"`,`"B"`,`"Y"` in `solution` and `guess`.

## Hints

- 首先尝试创建一个具有每个元素发生频率的数组。
- 为了在实现中简单明了，你可能需要使用其他方法和类。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def masterMind(self, solution: str, guess: str) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> masterMind(string solution, string guess) {
        
    }
};
```
