---
id: "1528"
slug: "shuffle-string"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","string"]
ac_rate: 79.30635072972169
likes: 66
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/shuffle-string/"
leetcode_com_url: "https://leetcode.com/problems/shuffle-string/"
---

# 1528. 重新排列字符串 / Shuffle String

## 中文题目

给你一个字符串 `s` 和一个 **长度相同** 的整数数组 `indices` 。

请你重新排列字符串 `s` ，其中第 `i` 个字符需要移动到 `indices[i]` 指示的位置。

返回重新排列后的字符串。

**示例 1：**

![](https://assets.leetcode.cn/aliyun-lc-upload/uploads/2020/07/26/q1.jpg)

```
输入：s = "codeleet", indices = [4,5,6,7,0,2,1,3]
输出："leetcode"
解释：如图所示，"codeleet" 重新排列后变为 "leetcode" 。
```

**示例 2：**

```
输入：s = "abc", indices = [0,1,2]
输出："abc"
解释：重新排列后，每个字符都还留在原来的位置上。
```

**提示：**

- `s.length == indices.length == n`
- `1 <= n <= 100`
- `s` 仅包含小写英文字母
- `0 <= indices[i] < n`
- `indices` 的所有的值都是 **唯一** 的

## English Statement

You are given a string `s` and an integer array `indices` of the **same length**. The string `s` will be shuffled such that the character at the `ith` position moves to `indices[i]` in the shuffled string.

Return *the shuffled string*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/07/09/q1.jpg)

```
Input: s = "codeleet", indices = [4,5,6,7,0,2,1,3]
Output: "leetcode"
Explanation: As shown, "codeleet" becomes "leetcode" after shuffling.
```

**Example 2:**

```
Input: s = "abc", indices = [0,1,2]
Output: "abc"
Explanation: After shuffling, each character remains in its position.
```

**Constraints:**

- `s.length == indices.length == n`
- `1 <= n <= 100`
- `s` consists of only lowercase English letters.
- `0 <= indices[i] < n`
- All values of `indices` are **unique**.

## Hints

- You can create an auxiliary string t of length n.
- Assign t\[indexes\[i\]\] to s\[i\] for each i from 0 to n-1.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string restoreString(string s, vector<int>& indices) {
        
    }
};
```
