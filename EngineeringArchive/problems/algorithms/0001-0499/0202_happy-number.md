---
id: "202"
slug: "happy-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["hash-table","math","two-pointers","floyds-cycle-finding-algorithm"]
ac_rate: 66.06879895313446
likes: 1837
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/happy-number/"
leetcode_com_url: "https://leetcode.com/problems/happy-number/"
---

# 202. 快乐数 / Happy Number

## 中文题目

编写一个算法来判断一个数 `n` 是不是快乐数。

**「快乐数」** 定义为：

- 对于一个正整数，每一次将该数替换为它每个位置上的数字的平方和。
- 然后重复这个过程直到这个数变为 1，也可能是 **无限循环** 但始终变不到 1。
- 如果这个过程 **结果为** 1，那么这个数就是快乐数。

如果 `n` 是 *快乐数* 就返回 `true` ；不是，则返回 `false` 。

**示例 1：**

```
输入：n = 19
输出：true
解释：
12 + 92 = 82
82 + 22 = 68
62 + 82 = 100
12 + 02 + 02 = 1
```

**示例 2：**

```
输入：n = 2
输出：false
```

**提示：**

- `1 <= n <= 231 - 1`

## English Statement

Write an algorithm to determine if a number `n` is happy.

A **happy number** is a number defined by the following process:

- Starting with any positive integer, replace the number by the sum of the squares of its digits.
- Repeat the process until the number equals 1 (where it will stay), or it **loops endlessly in a cycle** which does not include 1.
- Those numbers for which this process **ends in 1** are happy.

Return `true` *if* `n` *is a happy number, and* `false` *if not*.

**Example 1:**

```
Input: n = 19
Output: true
Explanation:
12 + 92 = 82
82 + 22 = 68
62 + 82 = 100
12 + 02 + 02 = 1
```

**Example 2:**

```
Input: n = 2
Output: false
```

**Constraints:**

- `1 <= n <= 231 - 1`

## Hints

_No hints available._

## Similar Questions

- [环形链表](https://leetcode.cn/problems/linked-list-cycle/) (Easy)
- [各位相加](https://leetcode.cn/problems/add-digits/) (Easy)
- [丑数](https://leetcode.cn/problems/ugly-number/) (Easy)
- [字符串转化后的各位数字之和](https://leetcode.cn/problems/sum-of-digits-of-string-after-convert/) (Easy)
- [美丽整数的最小增量](https://leetcode.cn/problems/minimum-addition-to-make-integer-beautiful/) (Medium)
- [使用质因数之和替换后可以取到的最小值](https://leetcode.cn/problems/smallest-value-after-replacing-with-sum-of-prime-factors/) (Medium)
- [统计能整除数字的位数](https://leetcode.cn/problems/count-the-digits-that-divide-a-number/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def isHappy(self, n: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool isHappy(int n) {
        
    }
};
```
