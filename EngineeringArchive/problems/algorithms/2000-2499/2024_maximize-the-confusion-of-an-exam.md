---
id: "2024"
slug: "maximize-the-confusion-of-an-exam"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","binary-search","prefix-sum","sliding-window"]
ac_rate: 65.31319886069771
likes: 360
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximize-the-confusion-of-an-exam/"
leetcode_com_url: "https://leetcode.com/problems/maximize-the-confusion-of-an-exam/"
---

# 2024. 考试的最大困扰度 / Maximize the Confusion of an Exam

## 中文题目

一位老师正在出一场由 `n` 道判断题构成的考试，每道题的答案为 true （用 `'T'` 表示）或者 false （用 `'F'` 表示）。老师想增加学生对自己做出答案的不确定性，方法是 **最大化** 有 **连续相同** 结果的题数。（也就是连续出现 true 或者连续出现 false）。

给你一个字符串 `answerKey` ，其中 `answerKey[i]` 是第 `i` 个问题的正确结果。除此以外，还给你一个整数 `k` ，表示你能进行以下操作的最多次数：

- 每次操作中，将问题的正确答案改为 `'T'` 或者 `'F'` （也就是将 `answerKey[i]` 改为 `'T'` 或者 `'F'` ）。

请你返回在不超过 `k` 次操作的情况下，**最大** 连续 `'T'` 或者 `'F'` 的数目。

**示例 1：**

```
输入：answerKey = "TTFF", k = 2
输出：4
解释：我们可以将两个 'F' 都变为 'T' ，得到 answerKey = "TTTT" 。
总共有四个连续的 'T' 。
```

**示例 2：**

```
输入：answerKey = "TFFT", k = 1
输出：3
解释：我们可以将最前面的 'T' 换成 'F' ，得到 answerKey = "FFFT" 。
或者，我们可以将第二个 'T' 换成 'F' ，得到 answerKey = "TFFF" 。
两种情况下，都有三个连续的 'F' 。
```

**示例 3：**

```
输入：answerKey = "TTFTTFTT", k = 1
输出：5
解释：我们可以将第一个 'F' 换成 'T' ，得到 answerKey = "TTTTTFTT" 。
或者我们可以将第二个 'F' 换成 'T' ，得到 answerKey = "TTFTTTTT" 。
两种情况下，都有五个连续的 'T' 。
```

**提示：**

- `n == answerKey.length`
- `1 <= n <= 5 * 104`
- `answerKey[i]` 要么是 `'T'` ，要么是 `'F'`
- `1 <= k <= n`

## English Statement

A teacher is writing a test with `n` true/false questions, with `'T'` denoting true and `'F'` denoting false. He wants to confuse the students by **maximizing** the number of **consecutive** questions with the **same** answer (multiple trues or multiple falses in a row).

You are given a string `answerKey`, where `answerKey[i]` is the original answer to the `ith` question. In addition, you are given an integer `k`, the maximum number of times you may perform the following operation:

- Change the answer key for any question to `'T'` or `'F'` (i.e., set `answerKey[i]` to `'T'` or `'F'`).

Return *the **maximum** number of consecutive* `'T'`s or `'F'`s *in the answer key after performing the operation at most* `k` *times*.

**Example 1:**

```
Input: answerKey = "TTFF", k = 2
Output: 4
Explanation: We can replace both the 'F's with 'T's to make answerKey = "TTTT".
There are four consecutive 'T's.
```

**Example 2:**

```
Input: answerKey = "TFFT", k = 1
Output: 3
Explanation: We can replace the first 'T' with an 'F' to make answerKey = "FFFT".
Alternatively, we can replace the second 'T' with an 'F' to make answerKey = "TFFF".
In both cases, there are three consecutive 'F's.
```

**Example 3:**

```
Input: answerKey = "TTFTTFTT", k = 1
Output: 5
Explanation: We can replace the first 'F' to make answerKey = "TTTTTFTT"
Alternatively, we can replace the second 'F' to make answerKey = "TTFTTTTT". 
In both cases, there are five consecutive 'T's.
```

**Constraints:**

- `n == answerKey.length`
- `1 <= n <= 5 * 104`
- `answerKey[i]` is either `'T'` or `'F'`
- `1 <= k <= n`

## Hints

- Can we use the maximum length at the previous position to help us find the answer for the current position?
- Can we use binary search to find the maximum consecutive same answer at every position?

## Similar Questions

- [至多包含 K 个不同字符的最长子串](https://leetcode.cn/problems/longest-substring-with-at-most-k-distinct-characters/) (Medium)
- [替换后的最长重复字符](https://leetcode.cn/problems/longest-repeating-character-replacement/) (Medium)
- [最大连续1的个数 III](https://leetcode.cn/problems/max-consecutive-ones-iii/) (Medium)
- [制作 m 束花所需的最少天数](https://leetcode.cn/problems/minimum-number-of-days-to-make-m-bouquets/) (Medium)
- [最长优雅子数组](https://leetcode.cn/problems/longest-nice-subarray/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def maxConsecutiveAnswers(self, answerKey: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxConsecutiveAnswers(string answerKey, int k) {
        
    }
};
```
