---
id: "2266"
slug: "count-number-of-texts"
difficulty: "Medium"
category: "Algorithms"
tags: ["hash-table","math","string","dynamic-programming"]
ac_rate: 52.45637822015535
likes: 167
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-number-of-texts/"
leetcode_com_url: "https://leetcode.com/problems/count-number-of-texts/"
---

# 2266. 统计打字方案数 / Count Number of Texts

## 中文题目

Alice 在给 Bob 用手机打字。数字到字母的 **对应** 如下图所示。

![](https://pic.leetcode.cn/1722224025-gsUAIv-image.png)

为了 **打出** 一个字母，Alice 需要 **按** 对应字母 `i` 次，`i` 是该字母在这个按键上所处的位置。

- 比方说，为了按出字母 `'s'` ，Alice 需要按 `'7'` 四次。类似的， Alice 需要按 `'5'` 两次得到字母 `'k'` 。
- 注意，数字 `'0'` 和 `'1'` 不映射到任何字母，所以 Alice **不** 使用它们。

但是，由于传输的错误，Bob 没有收到 Alice 打字的字母信息，反而收到了 **按键的字符串信息** 。

- 比方说，Alice 发出的信息为 `"bob"` ，Bob 将收到字符串 `"2266622"` 。

给你一个字符串 `pressedKeys` ，表示 Bob 收到的字符串，请你返回 Alice **总共可能发出多少种文字信息** 。

由于答案可能很大，将它对 `109 + 7` **取余** 后返回。

**示例 1：**

```
输入：pressedKeys = "22233"
输出：8
解释：
Alice 可能发出的文字信息包括：
"aaadd", "abdd", "badd", "cdd", "aaae", "abe", "bae" 和 "ce" 。
由于总共有 8 种可能的信息，所以我们返回 8 。
```

**示例 2：**

```
输入：pressedKeys = "222222222222222222222222222222222222"
输出：82876089
解释：
总共有 2082876103 种 Alice 可能发出的文字信息。
由于我们需要将答案对 109 + 7 取余，所以我们返回 2082876103 % (109 + 7) = 82876089 。
```

**提示：**

- `1 <= pressedKeys.length <= 105`
- `pressedKeys` 只包含数字 `'2'` 到 `'9'` 。

## English Statement

Alice is texting Bob using her phone. The **mapping** of digits to letters is shown in the figure below.

![](https://assets.leetcode.com/uploads/2022/03/15/1200px-telephone-keypad2svg.png)

In order to **add** a letter, Alice has to **press** the key of the corresponding digit `i` times, where `i` is the position of the letter in the key.

- For example, to add the letter `'s'`, Alice has to press `'7'` four times. Similarly, to add the letter `'k'`, Alice has to press `'5'` twice.
- Note that the digits `'0'` and `'1'` do not map to any letters, so Alice **does not** use them.

However, due to an error in transmission, Bob did not receive Alice's text message but received a **string of pressed keys** instead.

- For example, when Alice sent the message `"bob"`, Bob received the string `"2266622"`.

Given a string `pressedKeys` representing the string received by Bob, return *the **total number of possible text messages** Alice could have sent*.

Since the answer may be very large, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: pressedKeys = "22233"
Output: 8
Explanation:
The possible text messages Alice could have sent are:
"aaadd", "abdd", "badd", "cdd", "aaae", "abe", "bae", and "ce".
Since there are 8 possible messages, we return 8.
```

**Example 2:**

```
Input: pressedKeys = "222222222222222222222222222222222222"
Output: 82876089
Explanation:
There are 2082876103 possible text messages Alice could have sent.
Since we need to return the answer modulo 109 + 7, we return 2082876103 % (109 + 7) = 82876089.
```

**Constraints:**

- `1 <= pressedKeys.length <= 105`
- `pressedKeys` only consists of digits from `'2'` - `'9'`.

## Hints

- For a substring consisting of the same digit, how can we count the number of texts it could have originally represented?
- How can dynamic programming help us calculate the required answer?

## Similar Questions

- [电话号码的字母组合](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/) (Medium)
- [解码方法](https://leetcode.cn/problems/decode-ways/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countTexts(self, pressedKeys: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countTexts(string pressedKeys) {
        
    }
};
```
