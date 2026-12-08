---
id: "面试题 05.04"
slug: "closed-number-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["bit-manipulation"]
ac_rate: 35.58907090612344
likes: 77
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/closed-number-lcci/"
leetcode_com_url: "https://leetcode.com/problems/closed-number-lcci/"
---

# 面试题 05.04. 下一个数 / Closed Number LCCI

## 中文题目

下一个数。给定一个正整数，找出与其二进制表达式中1的个数相同且大小最接近的那两个数（一个略大，一个略小）。

**示例 1：**

```
 输入：num = 2（或者0b10）
 输出：[4, 1] 或者（[0b100, 0b1]）
```

**示例 2：**

```
 输入：num = 1
 输出：[2, -1]
```

**提示：**

1. `num` 的范围在\[1, 2147483647\]之间；
2. 如果找不到前一个或者后一个满足条件的正数，那么输出 -1。

## English Statement

Given a positive integer, print the next smallest and the next largest number that have the same number of 1 bits in their binary representation.

**Example1:**

```
 Input: num = 2 (0b10)
 Output: [4, 1] ([0b100, 0b1])
```

**Example2:**

```
 Input: num = 1
 Output: [2, -1]
```

**Note:**

1. `1 <= num <= 2147483647`
2. If there is no next smallest or next largest number, output -1.

## Hints

- 下一步：从每个蛮力解法开始。
- 下一个：想象一个二进制数，在整个数中分布一串1和0。假设你把一个1翻转成0，把一个0翻转成1。在什么情况下数会更大？在什么情况下数会更小？
- 下一步：如果你将1翻转成0，0翻转成1，假设 0 -> 1位更大，那么它就会变大。你如何使用这个来创建下一个最大的数字（具有相同数量的1）？
- 下一步：你能翻转0到1，创建下一个最大的数字吗？
- 下一步：把0翻转为1将创建一个更大的数字。索引越靠右，数字越大。如果有一个1001这样的数字，那么我们就想翻转最右边的0（创建1011）。但是如果有一个1010这样的数字，我们就不应该翻转最右边的1。
- 下一步：我们应该翻转最右边但非拖尾的0。数字1010会变成1110。完成后，我们需要把1翻转成0让数字尽可能小，但要大于原始数字（1010）。该怎么办？如何缩小数字？
- 下一步：我们可以通过将所有的1移动到翻转位的右侧，并尽可能地向右移动来缩小数字（在这个过程中去掉一个1）。
- 获取前一个：一旦你解决了“获取后一个”，请尝试翻转“获取前一个”的逻辑。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findClosedNumbers(self, num: int) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> findClosedNumbers(int num) {
        
    }
};
```
