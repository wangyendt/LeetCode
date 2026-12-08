---
id: "2739"
slug: "total-distance-traveled"
difficulty: "Easy"
category: "Algorithms"
tags: ["math","simulation"]
ac_rate: 57.17870464564259
likes: 59
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/total-distance-traveled/"
leetcode_com_url: "https://leetcode.com/problems/total-distance-traveled/"
---

# 2739. 总行驶距离 / Total Distance Traveled

## 中文题目

卡车有两个油箱。给你两个整数，`mainTank` 表示主油箱中的燃料（以升为单位），`additionalTank` 表示副油箱中的燃料（以升为单位）。

该卡车每耗费 `1` 升燃料都可以行驶 `10` km。每当主油箱使用了 `5` 升燃料时，如果副油箱至少有 `1` 升燃料，则会将 `1` 升燃料从副油箱转移到主油箱。

返回卡车可以行驶的最大距离。

注意：从副油箱向主油箱注入燃料不是连续行为。这一事件会在每消耗 `5` 升燃料时突然且立即发生。

**示例 1：**

```
输入：mainTank = 5, additionalTank = 10
输出：60
解释：
在用掉 5 升燃料后，主油箱中燃料还剩下 (5 - 5 + 1) = 1 升，行驶距离为 50km 。
在用掉剩下的 1 升燃料后，没有新的燃料注入到主油箱中，主油箱变为空。
总行驶距离为 60km 。
```

**示例 2：**

```
输入：mainTank = 1, additionalTank = 2
输出：10
解释：
在用掉 1 升燃料后，主油箱变为空。
总行驶距离为 10km 。
```

**提示：**

- `1 <= mainTank, additionalTank <= 100`

## English Statement

A truck has two fuel tanks. You are given two integers, `mainTank` representing the fuel present in the main tank in liters and `additionalTank` representing the fuel present in the additional tank in liters.

The truck has a mileage of `10` km per liter. Whenever `5` liters of fuel get used up in the main tank, if the additional tank has at least `1` liters of fuel, `1` liters of fuel will be transferred from the additional tank to the main tank.

Return *the maximum distance which can be traveled.*

**Note:** Injection from the additional tank is not continuous. It happens suddenly and immediately for every 5 liters consumed.

**Example 1:**

```
Input: mainTank = 5, additionalTank = 10
Output: 60
Explanation: 
After spending 5 litre of fuel, fuel remaining is (5 - 5 + 1) = 1 litre and distance traveled is 50km.
After spending another 1 litre of fuel, no fuel gets injected in the main tank and the main tank becomes empty.
Total distance traveled is 60km.
```

**Example 2:**

```
Input: mainTank = 1, additionalTank = 2
Output: 10
Explanation: 
After spending 1 litre of fuel, the main tank becomes empty.
Total distance traveled is 10km.

```

**Constraints:**

- `1 <= mainTank, additionalTank <= 100`

## Hints

- Avoid calculations in decimal to prevent precision errors.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def distanceTraveled(self, mainTank: int, additionalTank: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int distanceTraveled(int mainTank, int additionalTank) {
        
    }
};
```
