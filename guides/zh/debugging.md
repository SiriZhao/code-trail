# 编程题报错怎么办？编译错误、答案不匹配与样例失败

[中文首页](https://github.com/SiriZhao/code-trail) · [新手指南](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/index.md) · [实验手册 PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-zh.pdf) · [English](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/debugging.md)

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-sum-two-integers"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/debugging-zh.png" width="100%" alt="CodeTrail 码途 · 报错先看哪一行？ 用最小的例子找到第一个差别"></a>

**[打开调试练习](https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-sum-two-integers)** · [图解与随堂小测](https://sirizhao.github.io/code-trail/guides/debugging/) · [下载本页分享图](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/debugging-zh.png)

先别把整段代码删了重写。保留第一条错误提示和一组能让问题出现的输入。每次只改一处，再用同一组输入检查。

## 还没看见输出，就报了编译错误

打开 [C 语言第一题](https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-hello-world)。如果已有自己的答案，先复制留底。故意去掉 `printf` 行末的分号，再运行样例。编译器负责把代码翻译成能执行的指令。它读到下一行的 `return 0;` 才发现上一句没结束。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-hello-world"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/orig-hello-world-zh.png" width="100%" alt="编译错误示例。提示指向 return，根因是上一行漏写了分号"></a>

回到上一行补上 `;`，再试一次。接着检查有没有成对的英文引号和括号。看到第一条提示消失，再处理下一条。

## 能运行，却显示答案不匹配

[对照这次提交](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/c-mistake-zh.png)。先看第一个失败的测试，按**输入、期望、实际**三项读。输入为空也有意义，说明程序不需要人提供数字。这里期望的是 `·`，实际却提前出现了一个 `!`。把 `C!` 改成 `C·Path!`，再跑同一组。

## 样例对了，提交只过一部分

在[两数相加](https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-sum-two-integers)里，先用正数 `3 5`，再试有一个负数的 `-2 7`，最后试 `0 0`。三次应该得到 8、5、0。每道题都先看允许的输入范围，再挑恰好为零、刚好相等或达到上限的例子。

在[两站客流](https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-join)中，还能看到另一种常见误会。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-join"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/python-join-zh.png" width="100%" alt="写死 13 的程序碰巧通过第一组，第二组立即失败"></a>

## 可以照着写的求助记录

> 我在做“两站客流”。输入 0 9，我以为会得到 9，实际是 13。改成两个格子相加，再跑一次得到 9。

把这段话里的题名、输入、预测和结果换成自己的。需要反馈时带上浏览器版本和界面语言。隐去姓名、学号和私人草稿。

---

[下一页 · 每天先补一行](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/week.md) · [自测卡](https://github.com/SiriZhao/code-trail/blob/showcase/cards-zh.md) · [全科目录](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md)
