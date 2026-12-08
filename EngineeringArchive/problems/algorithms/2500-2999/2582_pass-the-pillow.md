---
id: "2582"
slug: "pass-the-pillow"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","simulation"]
ac_rate: 57.64466245427336
likes: 76
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/pass-the-pillow/"
leetcode_com_url: "https://leetcode.com/problems/pass-the-pillow/"
---

# 2582. 递枕头 / Pass the Pillow

## 中文题目

`n` 个人站成一排，按从 `1` 到 `n` 编号。最初，排在队首的第一个人拿着一个枕头。每秒钟，拿着枕头的人会将枕头传递给队伍中的下一个人。一旦枕头到达队首或队尾，传递方向就会改变，队伍会继续沿相反方向传递枕头。

- 例如，当枕头到达第 `n` 个人时，TA 会将枕头传递给第 `n - 1` 个人，然后传递给第 `n - 2` 个人，依此类推。

给你两个正整数 `n` 和 `time` ，返回 `time` 秒后拿着枕头的人的编号。

**示例 1：**

```
输入：n = 4, time = 5
输出：2
解释：队伍中枕头的传递情况为：1 -> 2 -> 3 -> 4 -> 3 -> 2 。
5 秒后，枕头传递到第 2 个人手中。
```

**示例 2：**

```
输入：n = 3, time = 2
输出：3
解释：队伍中枕头的传递情况为：1 -> 2 -> 3 。
2 秒后，枕头传递到第 3 个人手中。
```

**提示：**

- `2 <= n <= 1000`
- `1 <= time <= 1000`

**注意：**本题与 [3178.找出 K 秒后拿着球的孩子](https://leetcode.cn/problems/find-the-child-who-has-the-ball-after-k-seconds/) 一致。

## English Statement

There are `n` people standing in a line labeled from `1` to `n`. The first person in the line is holding a pillow initially. Every second, the person holding the pillow passes it to the next person standing in the line. Once the pillow reaches the end of the line, the direction changes, and people continue passing the pillow in the opposite direction.

- For example, once the pillow reaches the `nth` person they pass it to the `n - 1th` person, then to the `n - 2th` person and so on.

Given the two positive integers `n` and `time`, return *the index of the person holding the pillow after* `time` *seconds*.

**Example 1:**

```
Input: n = 4, time = 5
Output: 2
Explanation: People pass the pillow in the following way: 1 -> 2 -> 3 -> 4 -> 3 -> 2.
After five seconds, the 2nd person is holding the pillow.
```

**Example 2:**

```
Input: n = 3, time = 2
Output: 3
Explanation: People pass the pillow in the following way: 1 -> 2 -> 3.
After two seconds, the 3rd person is holding the pillow.
```

**Constraints:**

- `2 <= n <= 1000`
- `1 <= time <= 1000`

**Note:** This question is the same as [3178: Find the Child Who Has the Ball After K Seconds.](https://leetcode.com/problems/find-the-child-who-has-the-ball-after-k-seconds/description/)

## Hints

- Maintain two integer variables, direction and i, where direction denotes the current direction in which the pillow should pass, and i denotes an index of the person holding the pillow.
- While time is positive, update the current index with the current direction. If the index reaches the end of the line, multiply direction by - 1.

## Similar Questions

- [找到需要补充粉笔的学生编号](https://leetcode.cn/problems/find-the-student-that-will-replace-the-chalk/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int passThePillow(int n, int time) {
        
    }
};
```
