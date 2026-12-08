---
id: "3577"
slug: "count-the-number-of-computer-unlocking-permutations"
difficulty: "Medium"
category: "Algorithms"
tags: ["brainteaser","array","math","combinatorics"]
ac_rate: 63.593392630241425
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/count-the-number-of-computer-unlocking-permutations/"
leetcode_com_url: "https://leetcode.com/problems/count-the-number-of-computer-unlocking-permutations/"
---

# 3577. 统计计算机解锁顺序排列数 / Count the Number of Computer Unlocking Permutations

## 中文题目

给你一个长度为 `n` 的数组 `complexity`。

在房间里有 `n` 台 **上锁的** 计算机，这些计算机的编号为 0 到 `n - 1`，每台计算机都有一个 **唯一** 的密码。编号为 `i` 的计算机的密码复杂度为 `complexity[i]`。

编号为 0 的计算机密码已经 **解锁** ，并作为根节点。其他所有计算机必须通过它或其他已经解锁的计算机来解锁，具体规则如下：

- 可以使用编号为 `j` 的计算机的密码解锁编号为 `i` 的计算机，其中 `j` 是任何小于 `i` 的整数，且满足 `complexity[j] < complexity[i]`（即 `j < i` 并且 `complexity[j] < complexity[i]`）。
- 要解锁编号为 `i` 的计算机，你需要事先解锁一个编号为 `j` 的计算机，满足 `j < i` 并且 `complexity[j] < complexity[i]`。

求共有多少种 `[0, 1, 2, ..., (n - 1)]` 的排列方式，能够表示从编号为 0 的计算机（唯一初始解锁的计算机）开始解锁所有计算机的有效顺序。

由于答案可能很大，返回结果需要对 **10<sup>9</sup> + 7** 取余数。

**注意：**编号为 0 的计算机的密码已解锁，而 **不是** 排列中第一个位置的计算机密码已解锁。

**排列** 是一个数组中所有元素的重新排列。

**示例 1：**

**输入：** complexity = \[1,2,3\]

**输出：** 2

**解释：**

有效的排列有：

- \[0, 1, 2\]

  - 首先使用根密码解锁计算机 0。
  - 使用计算机 0 的密码解锁计算机 1，因为 `complexity[0] < complexity[1]`。
  - 使用计算机 1 的密码解锁计算机 2，因为 `complexity[1] < complexity[2]`。
- \[0, 2, 1\]

  - 首先使用根密码解锁计算机 0。
  - 使用计算机 0 的密码解锁计算机 2，因为 `complexity[0] < complexity[2]`。
  - 使用计算机 0 的密码解锁计算机 1，因为 `complexity[0] < complexity[1]`。

**示例 2：**

**输入：** complexity = \[3,3,3,4,4,4\]

**输出：** 0

**解释：**

没有任何排列能够解锁所有计算机。

**提示：**

- `2 <= complexity.length <= 105`
- `1 <= complexity[i] <= 109`

## English Statement

You are given an array `complexity` of length `n`.

There are `n` **locked** computers in a room with labels from 0 to `n - 1`, each with its own **unique** password. The password of the computer `i` has a complexity `complexity[i]`.

The password for the computer labeled 0 is **already** decrypted and serves as the root. All other computers must be unlocked using it or another previously unlocked computer, following this information:

- You can decrypt the password for the computer `i` using the password for computer `j`, where `j` is **any** integer less than `i` with a lower complexity. (i.e. `j < i` and `complexity[j] < complexity[i]`)
- To decrypt the password for computer `i`, you must have already unlocked a computer `j` such that `j < i` and `complexity[j] < complexity[i]`.

Find the number of permutations of `[0, 1, 2, ..., (n - 1)]` that represent a valid order in which the computers can be unlocked, starting from computer 0 as the only initially unlocked one.

Since the answer may be large, return it **modulo** 10<sup>9</sup> + 7.

**Note** that the password for the computer **with label** 0 is decrypted, and *not* the computer with the first position in the permutation.

**Example 1:**

**Input:** complexity = \[1,2,3\]

**Output:** 2

**Explanation:**

The valid permutations are:

- \[0, 1, 2\]

  - Unlock computer 0 first with root password.
  - Unlock computer 1 with password of computer 0 since `complexity[0] < complexity[1]`.
  - Unlock computer 2 with password of computer 1 since `complexity[1] < complexity[2]`.
- \[0, 2, 1\]

  - Unlock computer 0 first with root password.
  - Unlock computer 2 with password of computer 0 since `complexity[0] < complexity[2]`.
  - Unlock computer 1 with password of computer 0 since `complexity[0] < complexity[1]`.

**Example 2:**

**Input:** complexity = \[3,3,3,4,4,4\]

**Output:** 0

**Explanation:**

There are no possible permutations which can unlock all computers.

**Constraints:**

- `2 <= complexity.length <= 105`
- `1 <= complexity[i] <= 109`

## Hints

- Ensure that the element at index 0 has the unique minimum complexity (no other element can match its value).
- Fix index 0 as the first in the unlocking order.
- The remaining indices from `1` to `n - 1` can then be arranged arbitrarily, yielding `factorial(n - 1)` possible orders.

## Similar Questions

- [笨阶乘](https://leetcode.cn/problems/clumsy-factorial/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countPermutations(self, complexity: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countPermutations(vector<int>& complexity) {
        
    }
};
```
