---
id: "710"
slug: "random-pick-with-blacklist"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","math","binary-search","sorting","randomized"]
ac_rate: 43.39416102296376
likes: 259
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/random-pick-with-blacklist/"
leetcode_com_url: "https://leetcode.com/problems/random-pick-with-blacklist/"
---

# 710. 黑名单中的随机数 / Random Pick with Blacklist

## 中文题目

给定一个整数 `n` 和一个 **无重复** 黑名单整数数组 `blacklist` 。设计一种算法，从 `[0, n - 1]` 范围内的任意整数中选取一个 **未加入** 黑名单 `blacklist` 的整数。任何在上述范围内且不在黑名单 `blacklist` 中的整数都应该有 **同等的可能性** 被返回。

优化你的算法，使它最小化调用语言 **内置** 随机函数的次数。

实现 `Solution` 类:

- `Solution(int n, int[] blacklist)` 初始化整数 `n` 和被加入黑名单 `blacklist` 的整数
- `int pick()` 返回一个范围为 `[0, n - 1]` 且不在黑名单 `blacklist` 中的随机整数

**示例 1：**

```
输入
["Solution", "pick", "pick", "pick", "pick", "pick", "pick", "pick"]
[[7, [2, 3, 5]], [], [], [], [], [], [], []]
输出
[null, 0, 4, 1, 6, 1, 0, 4]

解释
Solution solution = new Solution(7, [2, 3, 5]);
solution.pick(); // 返回0，任何[0,1,4,6]的整数都可以。注意，对于每一个pick的调用，
                 // 0、1、4和6的返回概率必须相等(即概率为1/4)。
solution.pick(); // 返回 4
solution.pick(); // 返回 1
solution.pick(); // 返回 6
solution.pick(); // 返回 1
solution.pick(); // 返回 0
solution.pick(); // 返回 4
```

**提示:**

- `1 <= n <= 109`
- `0 <= blacklist.length <= min(105, n - 1)`
- `0 <= blacklist[i] < n`
- `blacklist` 中所有值都 **不同**
- `pick` 最多被调用 `2 * 104` 次

## English Statement

You are given an integer `n` and an array of **unique** integers `blacklist`. Design an algorithm to pick a random integer in the range `[0, n - 1]` that is **not** in `blacklist`. Any integer that is in the mentioned range and not in `blacklist` should be **equally likely** to be returned.

Optimize your algorithm such that it minimizes the number of calls to the **built-in** random function of your language.

Implement the `Solution` class:

- `Solution(int n, int[] blacklist)` Initializes the object with the integer `n` and the blacklisted integers `blacklist`.
- `int pick()` Returns a random integer in the range `[0, n - 1]` and not in `blacklist`.

**Example 1:**

```
Input
["Solution", "pick", "pick", "pick", "pick", "pick", "pick", "pick"]
[[7, [2, 3, 5]], [], [], [], [], [], [], []]
Output
[null, 0, 4, 1, 6, 1, 0, 4]

Explanation
Solution solution = new Solution(7, [2, 3, 5]);
solution.pick(); // return 0, any integer from [0,1,4,6] should be ok. Note that for every call of pick,
                 // 0, 1, 4, and 6 must be equally likely to be returned (i.e., with probability 1/4).
solution.pick(); // return 4
solution.pick(); // return 1
solution.pick(); // return 6
solution.pick(); // return 1
solution.pick(); // return 0
solution.pick(); // return 4
```

**Constraints:**

- `1 <= n <= 109`
- `0 <= blacklist.length <= min(105, n - 1)`
- `0 <= blacklist[i] < n`
- All the values of `blacklist` are **unique**.
- At most `2 * 104` calls will be made to `pick`.

## Hints

_No hints available._

## Similar Questions

- [随机数索引](https://leetcode.cn/problems/random-pick-index/) (Medium)
- [按权重随机选择](https://leetcode.cn/problems/random-pick-with-weight/) (Medium)
- [找出不同的二进制字符串](https://leetcode.cn/problems/find-unique-binary-string/) (Medium)

## Python3 Starter Code

```python
class Solution:

    def __init__(self, n: int, blacklist: List[int]):
        

    def pick(self) -> int:
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(n, blacklist)
# param_1 = obj.pick()
```

## C++ Starter Code

```cpp
class Solution {
public:
    Solution(int n, vector<int>& blacklist) {
        
    }
    
    int pick() {
        
    }
};

/**
 * Your Solution object will be instantiated and called as such:
 * Solution* obj = new Solution(n, blacklist);
 * int param_1 = obj->pick();
 */
```
