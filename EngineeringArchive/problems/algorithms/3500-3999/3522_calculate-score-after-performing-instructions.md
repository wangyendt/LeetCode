---
id: "3522"
slug: "calculate-score-after-performing-instructions"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","string","simulation"]
ac_rate: 58.582516859651356
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/calculate-score-after-performing-instructions/"
leetcode_com_url: "https://leetcode.com/problems/calculate-score-after-performing-instructions/"
---

# 3522. 执行指令后的得分 / Calculate Score After Performing Instructions

## 中文题目

给你两个数组：`instructions` 和 `values`，数组的长度均为 `n`。

你需要根据以下规则模拟一个过程：

- 从下标 `i = 0` 的第一个指令开始，初始得分为 0。
- 如果 `instructions[i]` 是 `"add"`：

  - 将 `values[i]` 加到你的得分中。
  - 移动到下一个指令 `(i + 1)`。
- 如果 `instructions[i]` 是 `"jump"`：

  - 移动到下标为 `(i + values[i])` 的指令，但不修改你的得分。

当以下任一情况发生时，过程会终止：

- 越界（即 `i < 0` 或 `i >= n`），或
- 尝试再次执行已经执行过的指令。被重复访问的指令不会再次执行。

返回过程结束时的得分。

**示例 1：**

**输入：** instructions = \["jump","add","add","jump","add","jump"\], values = \[2,1,3,1,-2,-3\]

**输出：** 1

**解释：**

从下标 0 开始模拟过程：

- 下标 0：指令是 `"jump"`，移动到下标 `0 + 2 = 2`。
- 下标 2：指令是 `"add"`，将 `values[2] = 3` 加到得分中，移动到下标 3。得分变为 3。
- 下标 3：指令是 `"jump"`，移动到下标 `3 + 1 = 4`。
- 下标 4：指令是 `"add"`，将 `values[4] = -2` 加到得分中，移动到下标 5。得分变为 1。
- 下标 5：指令是 `"jump"`，移动到下标 `5 + (-3) = 2`。
- 下标 2：已经访问过。过程结束。

**示例 2：**

**输入：** instructions = \["jump","add","add"\], values = \[3,1,1\]

**输出：** 0

**解释：**

从下标 0 开始模拟过程：

- 下标 0：指令是 `"jump"`，移动到下标 `0 + 3 = 3`。
- 下标 3：越界。过程结束。

**示例 3：**

**输入：** instructions = \["jump"\], values = \[0\]

**输出：** 0

**解释：**

从下标 0 开始模拟过程：

- 下标 0：指令是 `"jump"`，移动到下标 `0 + 0 = 0`。
- 下标 0：已经访问过。过程结束。

**提示：**

- `n == instructions.length == values.length`
- `1 <= n <= 105`
- `instructions[i]` 只能是 `"add"` 或 `"jump"`。
- `-105 <= values[i] <= 105`

## English Statement

You are given two arrays, `instructions` and `values`, both of size `n`.

You need to simulate a process based on the following rules:

- You start at the first instruction at index `i = 0` with an initial score of 0.
- If `instructions[i]` is `"add"`:

  - Add `values[i]` to your score.
  - Move to the next instruction `(i + 1)`.
- If `instructions[i]` is `"jump"`:

  - Move to the instruction at index `(i + values[i])` without modifying your score.

The process ends when you either:

- Go out of bounds (i.e., `i < 0 or i >= n`), or
- Attempt to revisit an instruction that has been previously executed. The revisited instruction is not executed.

Return your score at the end of the process.

**Example 1:**

**Input:** instructions = \["jump","add","add","jump","add","jump"\], values = \[2,1,3,1,-2,-3\]

**Output:** 1

**Explanation:**

Simulate the process starting at instruction 0:

- At index 0: Instruction is `"jump"`, move to index `0 + 2 = 2`.
- At index 2: Instruction is `"add"`, add `values[2] = 3` to your score and move to index 3. Your score becomes 3.
- At index 3: Instruction is `"jump"`, move to index `3 + 1 = 4`.
- At index 4: Instruction is `"add"`, add `values[4] = -2` to your score and move to index 5. Your score becomes 1.
- At index 5: Instruction is `"jump"`, move to index `5 + (-3) = 2`.
- At index 2: Already visited. The process ends.

**Example 2:**

**Input:** instructions = \["jump","add","add"\], values = \[3,1,1\]

**Output:** 0

**Explanation:**

Simulate the process starting at instruction 0:

- At index 0: Instruction is `"jump"`, move to index `0 + 3 = 3`.
- At index 3: Out of bounds. The process ends.

**Example 3:**

**Input:** instructions = \["jump"\], values = \[0\]

**Output:** 0

**Explanation:**

Simulate the process starting at instruction 0:

- At index 0: Instruction is `"jump"`, move to index `0 + 0 = 0`.
- At index 0: Already visited. The process ends.

**Constraints:**

- `n == instructions.length == values.length`
- `1 <= n <= 105`
- `instructions[i]` is either `"add"` or `"jump"`.
- `-105 <= values[i] <= 105`

## Hints

- Simulate the process step by step, following the rules for each instruction.
- Use a data structure to track which instructions have already been executed to detect revisits.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def calculateScore(self, instructions: List[str], values: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long calculateScore(vector<string>& instructions, vector<int>& values) {
        
    }
};
```
