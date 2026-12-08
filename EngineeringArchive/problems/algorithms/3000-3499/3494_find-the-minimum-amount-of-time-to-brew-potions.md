---
id: "3494"
slug: "find-the-minimum-amount-of-time-to-brew-potions"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","prefix-sum","simulation"]
ac_rate: 57.09557636422344
likes: 50
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-minimum-amount-of-time-to-brew-potions/"
leetcode_com_url: "https://leetcode.com/problems/find-the-minimum-amount-of-time-to-brew-potions/"
---

# 3494. 酿造药水需要的最少总时间 / Find the Minimum Amount of Time to Brew Potions

## 中文题目

给你两个长度分别为 `n` 和 `m` 的整数数组 `skill` 和 `mana` 。

在一个实验室里，有 `n` 个巫师，他们必须按顺序酿造 `m` 个药水。每个药水的法力值为 `mana[j]`，并且每个药水 **必须** 依次通过 **所有** 巫师处理，才能完成酿造。第 `i` 个巫师在第 `j` 个药水上处理需要的时间为 `timeij = skill[i] * mana[j]`。

由于酿造过程非常精细，药水在当前巫师完成工作后 **必须** 立即传递给下一个巫师并开始处理。这意味着时间必须保持 **同步**，确保每个巫师在药水到达时 **马上** 开始工作。

返回酿造所有药水所需的 **最短** 总时间。

**示例 1：**

**输入：** skill = \[1,5,2,4\], mana = \[5,1,4,2\]

**输出：** 110

**解释：**

| 药水编号 | 开始时间 | 巫师 0 完成时间 | 巫师 1 完成时间 | 巫师 2 完成时间 | 巫师 3 完成时间 |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 5 | 30 | 40 | 60 |
| 1 | 52 | 53 | 58 | 60 | 64 |
| 2 | 54 | 58 | 78 | 86 | 102 |
| 3 | 86 | 88 | 98 | 102 | 110 |

举个例子，为什么巫师 0 不能在时间 `t = 52` 前开始处理第 1 个药水，假设巫师们在时间 `t = 50` 开始准备第 1 个药水。时间 `t = 58` 时，巫师 2 已经完成了第 1 个药水的处理，但巫师 3 直到时间 `t = 60` 仍在处理第 0 个药水，无法马上开始处理第 1个药水。

**示例 2：**

**输入：** skill = \[1,1,1\], mana = \[1,1,1\]

**输出：** 5

**解释：**

1. 第 0 个药水的准备从时间 `t = 0` 开始，并在时间 `t = 3` 完成。
2. 第 1 个药水的准备从时间 `t = 1` 开始，并在时间 `t = 4` 完成。
3. 第 2 个药水的准备从时间 `t = 2` 开始，并在时间 `t = 5` 完成。

**示例 3：**

**输入：** skill = \[1,2,3,4\], mana = \[1,2\]

**输出：** 21

**提示：**

- `n == skill.length`
- `m == mana.length`
- `1 <= n, m <= 5000`
- `1 <= mana[i], skill[i] <= 5000`

## English Statement

You are given two integer arrays, `skill` and `mana`, of length `n` and `m`, respectively.

In a laboratory, `n` wizards must brew `m` potions *in order*. Each potion has a mana capacity `mana[j]` and **must** pass through **all** the wizards sequentially to be brewed properly. The time taken by the `ith` wizard on the `jth` potion is `timeij = skill[i] * mana[j]`.

Since the brewing process is delicate, a potion **must** be passed to the next wizard immediately after the current wizard completes their work. This means the timing must be *synchronized* so that each wizard begins working on a potion **exactly** when it arrives. ​

Return the **minimum** amount of time required for the potions to be brewed properly.

**Example 1:**

**Input:** skill = \[1,5,2,4\], mana = \[5,1,4,2\]

**Output:** 110

**Explanation:**

| Potion Number | Start time | Wizard 0 done by | Wizard 1 done by | Wizard 2 done by | Wizard 3 done by |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 5 | 30 | 40 | 60 |
| 1 | 52 | 53 | 58 | 60 | 64 |
| 2 | 54 | 58 | 78 | 86 | 102 |
| 3 | 86 | 88 | 98 | 102 | 110 |

As an example for why wizard 0 cannot start working on the 1<sup>st</sup> potion before time `t = 52`, consider the case where the wizards started preparing the 1<sup>st</sup> potion at time `t = 50`. At time `t = 58`, wizard 2 is done with the 1<sup>st</sup> potion, but wizard 3 will still be working on the 0<sup>th</sup> potion till time `t = 60`.

**Example 2:**

**Input:** skill = \[1,1,1\], mana = \[1,1,1\]

**Output:** 5

**Explanation:**

1. Preparation of the 0<sup>th</sup> potion begins at time `t = 0`, and is completed by time `t = 3`.
2. Preparation of the 1<sup>st</sup> potion begins at time `t = 1`, and is completed by time `t = 4`.
3. Preparation of the 2<sup>nd</sup> potion begins at time `t = 2`, and is completed by time `t = 5`.

**Example 3:**

**Input:** skill = \[1,2,3,4\], mana = \[1,2\]

**Output:** 21

**Constraints:**

- `n == skill.length`
- `m == mana.length`
- `1 <= n, m <= 5000`
- `1 <= mana[i], skill[i] <= 5000`

## Hints

- Maintain each wizard's earliest free time (for the last potion) as `f[i]`.
- Let `x` be the current mana value. Starting from `now = f[0]`, update `now = max(now + skill[i - 1] * x, f[i])` for `i in [1..n]`. Then, the final `f[n - 1] = now + skill[n - 1] * x` for this potion.
- Update all other `f` values by `f[i] = f[i + 1] - skill[i + 1] * x` for `i in [0..n - 2]` (in reverse order).

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minTime(self, skill: List[int], mana: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minTime(vector<int>& skill, vector<int>& mana) {
        
    }
};
```
