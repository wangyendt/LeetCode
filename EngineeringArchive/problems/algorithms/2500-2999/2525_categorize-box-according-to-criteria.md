---
id: "2525"
slug: "categorize-box-according-to-criteria"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 47.97541973005596
likes: 44
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/categorize-box-according-to-criteria/"
leetcode_com_url: "https://leetcode.com/problems/categorize-box-according-to-criteria/"
---

# 2525. 根据规则将箱子分类 / Categorize Box According to Criteria

## 中文题目

给你四个整数 `length` ，`width` ，`height` 和 `mass` ，分别表示一个箱子的三个维度和质量，请你返回一个表示箱子 **类别** 的字符串。

- 如果满足以下条件，那么箱子是 `"Bulky"` 的：

  - 箱子 **至少有一个** 维度大于等于 `104` 。
  - 或者箱子的 **体积** 大于等于 `109` 。
- 如果箱子的质量大于等于 `100` ，那么箱子是 `"Heavy"` 的。
- 如果箱子同时是 `"Bulky"` 和 `"Heavy"` ，那么返回类别为 `"Both"` 。
- 如果箱子既不是 `"Bulky"` ，也不是 `"Heavy"` ，那么返回类别为 `"Neither"` 。
- 如果箱子是 `"Bulky"` 但不是 `"Heavy"` ，那么返回类别为 `"Bulky"` 。
- 如果箱子是 `"Heavy"` 但不是 `"Bulky"` ，那么返回类别为 `"Heavy"` 。

**注意**，箱子的体积等于箱子的长度、宽度和高度的乘积。

**示例 1：**

```
输入：length = 1000, width = 35, height = 700, mass = 300
输出："Heavy"
解释：
箱子没有任何维度大于等于 104 。
体积为 24500000 <= 109 。所以不能归类为 "Bulky" 。
但是质量 >= 100 ，所以箱子是 "Heavy" 的。
由于箱子不是 "Bulky" 但是是 "Heavy" ，所以我们返回 "Heavy" 。
```

**示例 2：**

```
输入：length = 200, width = 50, height = 800, mass = 50
输出："Neither"
解释：
箱子没有任何维度大于等于 104 。
体积为 8 * 106 <= 109 。所以不能归类为 "Bulky" 。
质量小于 100 ，所以不能归类为 "Heavy" 。
由于不属于上述两者任何一类，所以我们返回 "Neither" 。
```

**提示：**

- `1 <= length, width, height <= 105`
- `1 <= mass <= 103`

## English Statement

Given four integers `length`, `width`, `height`, and `mass`, representing the dimensions and mass of a box, respectively, return *a string representing the **category** of the box*.

- The box is `"Bulky"` if:

  - **Any** of the dimensions of the box is greater or equal to `104`.
  - Or, the **volume** of the box is greater or equal to `109`.
- If the mass of the box is greater or equal to `100`, it is `"Heavy".`
- If the box is both `"Bulky"` and `"Heavy"`, then its category is `"Both"`.
- If the box is neither `"Bulky"` nor `"Heavy"`, then its category is `"Neither"`.
- If the box is `"Bulky"` but not `"Heavy"`, then its category is `"Bulky"`.
- If the box is `"Heavy"` but not `"Bulky"`, then its category is `"Heavy"`.

**Note** that the volume of the box is the product of its length, width and height.

**Example 1:**

```
Input: length = 1000, width = 35, height = 700, mass = 300
Output: "Heavy"
Explanation: 
None of the dimensions of the box is greater or equal to 104. 
Its volume = 24500000 <= 109. So it cannot be categorized as "Bulky".
However mass >= 100, so the box is "Heavy".
Since the box is not "Bulky" but "Heavy", we return "Heavy".
```

**Example 2:**

```
Input: length = 200, width = 50, height = 800, mass = 50
Output: "Neither"
Explanation: 
None of the dimensions of the box is greater or equal to 104.
Its volume = 8 * 106 <= 109. So it cannot be categorized as "Bulky".
Its mass is also less than 100, so it cannot be categorized as "Heavy" either. 
Since its neither of the two above categories, we return "Neither".
```

**Constraints:**

- `1 <= length, width, height <= 105`
- `1 <= mass <= 103`

## Hints

- Use conditional statements to find the right category of the box.

## Similar Questions

- [Fizz Buzz](https://leetcode.cn/problems/fizz-buzz/) (Easy)
- [找出井字棋的获胜者](https://leetcode.cn/problems/find-winner-on-a-tic-tac-toe-game/) (Easy)
- [最好的扑克手牌](https://leetcode.cn/problems/best-poker-hand/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def categorizeBox(self, length: int, width: int, height: int, mass: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string categorizeBox(int length, int width, int height, int mass) {
        
    }
};
```
