---
id: "面试题 03.05"
slug: "sort-of-stacks-lcci"
difficulty: "Medium"
category: "LCCI"
tags: ["stack","design","monotonic-stack"]
ac_rate: 54.21255245968887
likes: 114
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/sort-of-stacks-lcci/"
leetcode_com_url: "https://leetcode.com/problems/sort-of-stacks-lcci/"
---

# 面试题 03.05. 栈排序 / Sort of Stacks LCCI

## 中文题目

栈排序。 编写程序，对栈进行排序使最小元素位于栈顶。最多只能使用一个其他的临时栈存放数据，但不得将元素复制到别的数据结构（如数组）中。该栈支持如下操作：`push`、`pop`、`peek` 和 `isEmpty`。当栈为空时，`peek` 返回 -1。

**示例 1：**

```
 输入：
["SortedStack", "push", "push", "peek", "pop", "peek"]
[[], [1], [2], [], [], []]
 输出：
[null,null,null,1,null,2]
```

**示例 2：**

```
 输入： 
["SortedStack", "pop", "pop", "push", "pop", "isEmpty"]
[[], [], [], [1], [], []]
 输出：
[null,null,null,null,null,true]
```

**提示：**

1. 栈中的元素数目在\[0, 5000\]范围内。

## English Statement

Write a program to sort a stack such that the smallest items are on the top. You can use an additional temporary stack, but you may not copy the elements into any other data structure (such as an array). The stack supports the following operations: `push`, `pop`, `peek`, and `isEmpty`. When the stack is empty, `peek` should return -1.

**Example1:**

```
 Input: 
["SortedStack", "push", "push", "peek", "pop", "peek"]
[[], [1], [2], [], [], []]
 Output: 
[null,null,null,1,null,2]
```

**Example2:**

```
 Input:  
["SortedStack", "pop", "pop", "push", "pop", "isEmpty"]
[[], [], [], [1], [], []]
 Output: 
[null,null,null,null,null,true]
```

**Note:**

1. The total number of elements in the stack is within the range \[0, 5000\].

## Hints

- 排序数组的一种方法是遍历数组，并将每个元素按排序顺序插入到一个新数组中。你可以用一个栈实现吗？
- 假设二级栈已排序。你能按顺序插入元素吗？你可能需要一些额外的存储空间。你可以使用什么额外的存储？
- 保持二级栈的排序顺序，最大的元素在顶部。使用主栈进行额外的存储。

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class SortedStack:

    def __init__(self):
        

    def push(self, val: int) -> None:
        

    def pop(self) -> None:
        

    def peek(self) -> int:
        

    def isEmpty(self) -> bool:
        


# Your SortedStack object will be instantiated and called as such:
# obj = SortedStack()
# obj.push(val)
# obj.pop()
# param_3 = obj.peek()
# param_4 = obj.isEmpty()
```

## C++ Starter Code

```cpp
class SortedStack {
public:
    SortedStack() {
        
    }
    
    void push(int val) {
        
    }
    
    void pop() {
        
    }
    
    int peek() {
        
    }
    
    bool isEmpty() {
        
    }
};

/**
 * Your SortedStack object will be instantiated and called as such:
 * SortedStack* obj = new SortedStack();
 * obj->push(val);
 * obj->pop();
 * int param_3 = obj->peek();
 * bool param_4 = obj->isEmpty();
 */
```
