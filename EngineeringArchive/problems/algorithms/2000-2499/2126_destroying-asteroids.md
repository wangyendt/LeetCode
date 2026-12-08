---
id: "2126"
slug: "destroying-asteroids"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","array","sorting"]
ac_rate: 56.66094018428861
likes: 52
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/destroying-asteroids/"
leetcode_com_url: "https://leetcode.com/problems/destroying-asteroids/"
---

# 2126. 摧毁小行星 / Destroying Asteroids

## 中文题目

给你一个整数 `mass` ，它表示一颗行星的初始质量。再给你一个整数数组 `asteroids` ，其中 `asteroids[i]` 是第 `i` 颗小行星的质量。

你可以按 **任意顺序** 重新安排小行星的顺序，然后让行星跟它们发生碰撞。如果行星碰撞时的质量 **大于等于** 小行星的质量，那么小行星被 **摧毁** ，并且行星会 **获得** 这颗小行星的质量。否则，行星将被摧毁。

如果所有小行星 **都** 能被摧毁，请返回 `true` ，否则返回 `false` 。

**示例 1：**

```
输入：mass = 10, asteroids = [3,9,19,5,21]
输出：true
解释：一种安排小行星的方式为 [9,19,5,3,21] ：
- 行星与质量为 9 的小行星碰撞。新的行星质量为：10 + 9 = 19
- 行星与质量为 19 的小行星碰撞。新的行星质量为：19 + 19 = 38
- 行星与质量为 5 的小行星碰撞。新的行星质量为：38 + 5 = 43
- 行星与质量为 3 的小行星碰撞。新的行星质量为：43 + 3 = 46
- 行星与质量为 21 的小行星碰撞。新的行星质量为：46 + 21 = 67
所有小行星都被摧毁。
```

**示例 2：**

```
输入：mass = 5, asteroids = [4,9,23,4]
输出：false
解释：
行星无论如何没法获得足够质量去摧毁质量为 23 的小行星。
行星把别的小行星摧毁后，质量为 5 + 4 + 9 + 4 = 22 。
它比 23 小，所以无法摧毁最后一颗小行星。
```

**提示：**

- `1 <= mass <= 105`
- `1 <= asteroids.length <= 105`
- `1 <= asteroids[i] <= 105`

## English Statement

You are given an integer `mass`, which represents the original mass of a planet. You are further given an integer array `asteroids`, where `asteroids[i]` is the mass of the `ith` asteroid.

You can arrange for the planet to collide with the asteroids in **any arbitrary order**. If the mass of the planet is **greater than or equal to** the mass of the asteroid, the asteroid is **destroyed** and the planet **gains** the mass of the asteroid. Otherwise, the planet is destroyed.

Return `true` *if **all** asteroids can be destroyed. Otherwise, return* `false`*.*

**Example 1:**

```
Input: mass = 10, asteroids = [3,9,19,5,21]
Output: true
Explanation: One way to order the asteroids is [9,19,5,3,21]:
- The planet collides with the asteroid with a mass of 9. New planet mass: 10 + 9 = 19
- The planet collides with the asteroid with a mass of 19. New planet mass: 19 + 19 = 38
- The planet collides with the asteroid with a mass of 5. New planet mass: 38 + 5 = 43
- The planet collides with the asteroid with a mass of 3. New planet mass: 43 + 3 = 46
- The planet collides with the asteroid with a mass of 21. New planet mass: 46 + 21 = 67
All asteroids are destroyed.
```

**Example 2:**

```
Input: mass = 5, asteroids = [4,9,23,4]
Output: false
Explanation: 
The planet cannot ever gain enough mass to destroy the asteroid with a mass of 23.
After the planet destroys the other asteroids, it will have a mass of 5 + 4 + 9 + 4 = 22.
This is less than 23, so a collision would not destroy the last asteroid.
```

**Constraints:**

- `1 <= mass <= 105`
- `1 <= asteroids.length <= 105`
- `1 <= asteroids[i] <= 105`

## Hints

- Choosing the asteroid to collide with can be done greedily.
- If an asteroid will destroy the planet, then every bigger asteroid will also destroy the planet.
- You only need to check the smallest asteroid at each collision. If it will destroy the planet, then every other asteroid will also destroy the planet.
- Sort the asteroids in non-decreasing order by mass, then greedily try to collide with the asteroids in that order.

## Similar Questions

- [小行星碰撞](https://leetcode.cn/problems/asteroid-collision/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def asteroidsDestroyed(self, mass: int, asteroids: List[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool asteroidsDestroyed(int mass, vector<int>& asteroids) {
        
    }
};
```
