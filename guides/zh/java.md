# Java 集合入门，ArrayList 的 remove 到底删了什么？

[中文首页](https://github.com/SiriZhao/code-trail) · [新手指南](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/index.md) · [实验手册 PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-zh.pdf) · [English](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/java.md)

<a href="https://sirizhao.github.io/code-trail/learn/java/"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/java-zh.png" width="100%" alt="CodeTrail 码途 · 删掉的是 1 还是 7？ 在纸上追踪两次删除，逐行验证"></a>

**[打开 Java 自测](https://sirizhao.github.io/code-trail/learn/java/)** · [图解与随堂小测](https://sirizhao.github.io/code-trail/guides/java/) · [下载本页分享图](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/java-zh.png)

在纸上写下四个数 `1 7 9 1`，再给它们编上从 0 开始的号码。今天只追踪两次删除。**打开题卡就能做，不需要发送程序。**

## 先猜第一行

[打开 Java 集合自测](https://sirizhao.github.io/code-trail/learn/java/)。列表里有两个数字 1，可下面这一句删掉的却是 7。把手指放到下标 1，看看它下面的数。

~~~java
a.remove(1)
~~~

这里的 1 指**位置**。编号 0 是第一个格子，编号 1 是第二个。删除后，这个方法把刚删掉的 7 交回来。列表还剩 `1 9 1`。

## 再按值删一次

题卡接下来用 `Integer.valueOf(1)` 把 1 作为一个要寻找的整数对象传进去。现在删的是第一个**值等于 1** 的元素。因为找到了，返回 `true`。剩下 `9 1`，再取 `a.get(0)` 就得到 9。

| 看到的结果 | 此时列表里还有什么 |
| --- | --- |
| `7` | `1 9 1` |
| `true` | `9 1` |
| `9` | `9 1` |

打开[三步推演](https://sirizhao.github.io/code-trail/?lang=zh#/exams/java?task=pen-java-remove)，按顺序填写。写完用一句话讲给同学听，第一次指定的是座位号，第二次要找的是座位上的值。

**换一组试试**　若一开始是 `4 1 4`，按下标 1 删掉 1，再按值找 1 就会失败，返回 `false`。

读题、自测和推演可以先完成。若另外选择在线运行 Java 程序，先看清第三方接收的代码和输入。服务可能不可用，也可能保留提交。想留在本机练习，可以继续推演。

---

[下一页 · 零分和缺考一样吗？](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/javascript.md) · [自测卡](https://github.com/SiriZhao/code-trail/blob/showcase/cards-zh.md) · [全科目录](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md)
