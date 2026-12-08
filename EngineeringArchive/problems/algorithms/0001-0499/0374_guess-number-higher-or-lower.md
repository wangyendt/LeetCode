---
id: "374"
slug: "guess-number-higher-or-lower"
difficulty: "Easy"
category: "Algorithms"
tags: ["binary-search","interactive"]
ac_rate: 53.33923217516309
likes: 380
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/guess-number-higher-or-lower/"
leetcode_com_url: "https://leetcode.com/problems/guess-number-higher-or-lower/"
---

# 374. 猜数字大小 / Guess Number Higher or Lower

## 中文题目

我们正在玩猜数字游戏。猜数字游戏的规则如下：

我会从 `1` 到 `n` 随机选择一个数字。 请你猜选出的是哪个数字。（我选的数字在整个游戏中保持不变）。

如果你猜错了，我会告诉你，我选出的数字比你猜测的数字大了还是小了。

你可以通过调用一个预先定义好的接口 `int guess(int num)` 来获取猜测结果，返回值一共有三种可能的情况：

- `-1`：你猜的数字比我选出的数字大 （即 `num > pick`）。
- `1`：你猜的数字比我选出的数字小 （即 `num < pick`）。
- `0`：你猜的数字与我选出的数字相等。（即 `num == pick`）。

返回我选出的数字。

**示例 1：**

```
输入：n = 10, pick = 6
输出：6
```

**示例 2：**

```
输入：n = 1, pick = 1
输出：1
```

**示例 3：**

```
输入：n = 2, pick = 1
输出：1
```

**提示：**

- `1 <= n <= 231 - 1`
- `1 <= pick <= n`

## English Statement

We are playing the Guess Game. The game is as follows:

I pick a number from `1` to `n`. You have to guess which number I picked (the number I picked stays the same throughout the game).

Every time you guess wrong, I will tell you whether the number I picked is higher or lower than your guess.

You call a pre-defined API `int guess(int num)`, which returns three possible results:

- `-1`: Your guess is higher than the number I picked (i.e. `num > pick`).
- `1`: Your guess is lower than the number I picked (i.e. `num < pick`).
- `0`: your guess is equal to the number I picked (i.e. `num == pick`).

Return *the number that I picked*.

**Example 1:**

```
Input: n = 10, pick = 6
Output: 6
```

**Example 2:**

```
Input: n = 1, pick = 1
Output: 1
```

**Example 3:**

```
Input: n = 2, pick = 1
Output: 1
```

**Constraints:**

- `1 <= n <= 231 - 1`
- `1 <= pick <= n`

## Hints

_No hints available._

## Similar Questions

- [第一个错误的版本](https://leetcode.cn/problems/first-bad-version/) (Easy)
- [猜数字大小 II](https://leetcode.cn/problems/guess-number-higher-or-lower-ii/) (Medium)
- [找到 K 个最接近的元素](https://leetcode.cn/problems/find-k-closest-elements/) (Medium)

## Python3 Starter Code

```python
# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
/** 
 * Forward declaration of guess API.
 * @param  num   your guess
 * @return 	     -1 if num is higher than the picked number
 *			      1 if num is lower than the picked number
 *               otherwise return 0
 * int guess(int num);
 */

class Solution {
public:
    int guessNumber(int n) {
        
    }
};
```
