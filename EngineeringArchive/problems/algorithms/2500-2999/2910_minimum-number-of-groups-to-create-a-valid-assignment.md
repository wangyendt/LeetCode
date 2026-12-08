---
id: "2910"
slug: "minimum-number-of-groups-to-create-a-valid-assignment"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","hash-table"]
ac_rate: 31.175468483816015
likes: 35
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-number-of-groups-to-create-a-valid-assignment/"
leetcode_com_url: "https://leetcode.com/problems/minimum-number-of-groups-to-create-a-valid-assignment/"
---

# 2910. 合法分组的最少组数 / Minimum Number of Groups to Create a Valid Assignment

## 中文题目

给你一组带编号的 `balls` 并要求将它们分类到盒子里，以便均衡地分配。你必须遵守两条规则：

- 同一个盒子里的球必须具有相同的编号。但是，如果你有多个相同编号的球，你可以把它们放在不同的盒子里。
- 最大的盒子只能比最小的盒子多一个球。

返回遵循上述规则排列这些球所需要的盒子的最小数目。

**示例 1：**

```
输入：balls = [3,2,3,2,3]
输出：2
解释：一个得到 2 个分组的方案如下，中括号内的数字都是下标：
我们可以如下排列 balls 到盒子里：
- [3,3,3]
- [2,2]
两个盒子之间的大小差没有超过 1。
```

**示例 2：**

```
输入：balls = [10,10,10,3,1,1]
输出：4
解释：我们可以如下排列 balls 到盒子里：
- [10]
- [10,10]
- [3]
- [1,1]
无法得到一个遵循上述规则且小于 4 盒的答案。例如，把所有三个编号为 10 的球都放在一个盒子里，就会打破盒子之间最大尺寸差异的规则。
```

**提示：**

- `1 <= balls.length <= 105`
- `1 <= balls[i] <= 109`

## English Statement

You are given a collection of numbered `balls` and instructed to sort them into boxes for a nearly balanced distribution. There are two rules you must follow:

- Balls with the same box must have the same value. But, if you have more than one ball with the same number, you can put them in different boxes.
- The biggest box can only have one more ball than the smallest box.

​Return the *fewest number of boxes* to sort these balls following these rules.

**Example 1:**

**Input:**   balls = \[3,2,3,2,3\]

**Output:**   2

**Explanation:**

We can sort `balls` into boxes as follows:

- `[3,3,3]`
- `[2,2]`

The size difference between the two boxes doesn't exceed one.

**Example 2:**

**Input:**   balls = \[10,10,10,3,1,1\]

**Output:**   4

**Explanation:**

We can sort `balls` into boxes as follows:

- `[10]`
- `[10,10]`
- `[3]`
- `[1,1]`

You can't use fewer than four boxes while still following the rules. For example, putting all three balls numbered 10 in one box would break the rule about the maximum size difference between boxes.

**Constraints:**

- `1 <= nums.length <= 105`
- `1 <= nums[i] <= 109`

## Hints

- Calculate the frequency of each number.
- For each `x` in the range `[1, minimum_frequency]`, try to create groups with either `x` or `x + 1` indices assigned to them while minimizing the total number of groups.
- For each distinct number, using its frequency, check that all its occurrences can be assigned to groups of size `x` or `x + 1` while minimizing the number of groups used.
- To get the minimum number of groups needed for a number having frequency `f` to be assigned to groups of size `x` or `x + 1`, let `a = f / (x + 1)` and `b = f % (x + 1)`.

  - If `b == 0`, then we can simply create `a` groups of size `x + 1`.
  - If `x - b <= a`, we can have `a - (x - b)` groups of size `x + 1` and `x - b + 1` groups of size `x`. So, in total, we have `a + 1` groups.
  - Otherwise, it's impossible.
- The minimum number of groups needed for some `x` is the total minimized number of groups needed for each distinct number.
- The answer is the minimum number of groups needed for each `x` in the range `[1, minimum_frequency]`.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minGroupsForValidAssignment(self, balls: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minGroupsForValidAssignment(vector<int>& balls) {
        
    }
};
```
