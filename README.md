<h1 align="center"><a href="https://sirizhao.github.io/code-trail/learn/"><picture><source media="(max-width: 640px), (min-width: 768px) and (max-width: 899px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/compact-zh.png"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/cover-zh.png" width="100%" alt="CodeTrail 码途 · 课后练代码，考前做整卷。选一门课试试，免注册"></picture></a></h1>

<p align="center">
  <a href="https://sirizhao.github.io/code-trail/learn/"><strong>选科</strong></a> ·
  <a href="https://sirizhao.github.io/code-trail/?lang=zh#/bank">题库</a> ·
  <a href="https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md">试卷</a> ·
  <a href="https://github.com/SiriZhao/code-trail/blob/showcase/start-zh.md">导览</a> ·
  <a href="https://github.com/SiriZhao/code-trail/blob/showcase/README.md"><strong>English</strong></a>
</p>

**CodeTrail 码途** 是给刚学编程的学生用的免费在线刷题平台。在浏览器里读一小节课，改几行代码，马上看运行结果。考前可以做限时模拟卷，弄清楚哪一步丢了分。**免注册，手机和电脑都能用。**

**[写第一段代码](https://sirizhao.github.io/code-trail/?lang=zh#/courses/chapter-1)** · [手机填空](https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-read-1) · [新手图解](https://sirizhao.github.io/code-trail/guides/) · [手册 PDF](https://sirizhao.github.io/code-trail/guides/first-lab-zh.pdf)

**[打印 40 页入门手册](https://github.com/SiriZhao/code-trail/blob/showcase/handbooks/README.md)** · [选一张随堂题卡](https://github.com/SiriZhao/code-trail/blob/showcase/cards-zh.md) · [带全班练十分钟](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/teach.md)

## 先让电脑跟你打个招呼

第一次写代码，不用安装软件，也不用先学会 GitHub。打开[第一课](https://sirizhao.github.io/code-trail/?lang=zh#/courses/chapter-1)，网页里已经写好了一段 C 语言程序。**今天只改一个词。**

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/courses/chapter-1"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: reduce), (min-width: 768px) and (max-width: 899px) and (prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-compact-zh.png"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-zh.png"><source media="(max-width: 640px), (min-width: 768px) and (max-width: 899px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-compact-zh.gif"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-zh.gif" width="100%" alt="C 语言第一课实录。把 Hello 换成 Hi，删除第一个换行，观察两行如何变成一行，再还原示例。点击动手试试"></picture></a>

1. 点 **运行示例**。框下会分两行出现 `Hello!` 和 `Welcome!`。程序显示给你的文字叫作**输出**。
2. 在代码框里找第一处 `Hello!`，只把 `Hello` 换成 `Hi`。引号、感叹号和后面的 `\n` 都留下。再运行，第一行就会变成 `Hi!`。
3. 先猜一猜，删掉 `Hi!` 后面的 `\n` 会怎样？试过后点 **还原示例**，再运行一次。

<details>
<summary><strong>看结果，顺便读懂第一行代码</strong></summary>

~~~c
printf("Hi!\n");
~~~

`printf` 让屏幕显示双引号里的内容。`\n` 表示换行，删掉它，两句话就会挨在一起，变成 `Hi!Welcome!`。行尾的 `;` 告诉 C 语言这条指令写完了。

**再试一个小挑战**　让第一行显示 `Good morning!`，第二行保持原样。[看原始示例](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/course-original-zh.png) · [看改后的结果](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/course-hi-zh.png)

</details>

**[我也来改一个词](https://sirizhao.github.io/code-trail/?lang=zh#/courses/chapter-1)** · [分步图解](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/first-program.md) · [我该先学哪门课？](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/choose.md) · [常用词中英对照](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/terms.md)

## 第一次交题，为什么运行成功却没得分？

打开 [Hello, C·Path!](https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-hello-world)。这道题要求输出一句固定的问候，**不需要填任何输入**。先让初始代码跑一次。

| 按钮 | 适合什么时候点 |
| --- | --- |
| **运行** | 想知道这段代码会输出什么 |
| **运行样例** | 想和题目给的例子比一比 |
| **提交本地测试** | 准备检查整组数据、记录这次作答 |

程序顺利跑完，只说明它能执行。上面这道题的初始代码能打印 `Hello, C!`，题目却要 `Hello, C·Path!`。从第一个字母开始数，逗号和空格各算一个字符。**第 9 个字符有什么不同？**

<details>
<summary><strong>我找到差别了，怎么从 0/1 改到 1/1？</strong></summary>

把原来双引号里的 `Hello, C!` 换成 `Hello, C·Path!`，保留结尾的 `\n`。中间是可以从题面复制的中点 `·`。先点 **运行样例**，再点 **提交本地测试**。看见 **1/1**，这题就通过了。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-hello-world"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/c-mistake-zh.png" width="100%" alt="第一次提交的结果。第 1 行第 9 列，期望中点，实际是感叹号"></a>

[对照通过截图](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/c-solved-zh.png) · [下一题，读两个数再求和](https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-sum-two-integers) · [跟着做两道 C 语言题](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/c.md)

</details>

**用手机练习时**，先在 **题目** 看要求，切到 **代码** 修改。需要输入数字时，往下找 **自定义输入**。运行后在 **结果** 看反馈，想修改再点 **代码**。[看手机操作图](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/mobile.md)

## 想从 Python 开始？试试两站客流

第一站上来 8 人，第二站又上来 5 人。怎样让电脑自己算出一共上来多少人？

1. 先做[拆开一行数据](https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-read-1)。选 `split`，点 **检查答案**。它能把一行文字按空白拆成两份，转成整数后就能相加。
2. 打开[两站客流](https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-join)。题目已替你读好两个数，放进名叫 `a` 的列表。像一排编号从 0 开始的格子，`a[0]` 是第一站，`a[1]` 是第二站。
3. 在整段程序里找到下面这个小片段。只把 `return 0` 那一行改成下方第二行，其余都保留。行首留四个空格。`return` 负责把算好的结果交回去。

~~~python
def solve(a):
    return a[0] + a[1]
~~~

在 **自定义输入** 填 `8 5`，用空格隔开。点 **运行**，应该得到 `13`。换成 `0 9` 再试，应该得到 `9`。现在点 **运行样例** 看两组例子，再 **提交本地测试** 看六组测试。

<details>
<summary><strong>明明得到了 13，为什么只过了 1/6？</strong></summary>

如果写的是 `return 13`，换一车乘客，程序还是只会回答 13。第 2 组输入 `0 9` 就能揭穿这个问题。把固定数字换成两个格子的和，六组才能全部通过。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-join"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/python-join-zh.png" width="100%" alt="写死 13 时只过 1 组。第二组期望 9，实际仍是 13"></a>

[看输入和输出](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/py-run-zh.png) · [看两个样例](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/py-examples-zh.png) · [看六组通过](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/py-solved-zh.png)

</details>

**[自己算一次](https://sirizhao.github.io/code-trail/?lang=zh#/practice/python-join)** · [Python 图解教程](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/python.md) · [报错时按这几步查](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/debugging.md) · [七天练习表](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/week.md)

## Python 会把零分改成 -1 吗？

`a` 的成绩是 0，`c` 还没录入。猜猜程序会打印什么，**点一个答案看讲解**。

~~~python
marks = {"a": 0,
         "b": None}
x = marks.get("a", -1)
y = marks.get("c", -1)
print(x, y)
~~~

<p align="center"><a href="https://sirizhao.github.io/code-trail/learn/python/#pick-a"><picture><source media="(max-width: 640px), (min-width: 768px) and (max-width: 899px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/choice-a.png"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/answer-a.png" width="31%" alt="A -1 -1"></picture></a> <a href="https://sirizhao.github.io/code-trail/learn/python/#pick-b"><picture><source media="(max-width: 640px), (min-width: 768px) and (max-width: 899px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/choice-b.png"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/answer-b.png" width="31%" alt="B 0 -1"></picture></a> <a href="https://sirizhao.github.io/code-trail/learn/python/#pick-c"><picture><source media="(max-width: 640px), (min-width: 768px) and (max-width: 899px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/choice-c.png"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/answer-c.png" width="31%" alt="C 0 None"></picture></a></p>

如果换成 `marks["a"] or -1`，结果还一样吗？[继续做三步推演](https://sirizhao.github.io/code-trail/?lang=zh#/exams/python?task=pen-python-truth)，再帮老师写个[补考登记程序](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-python-attempts)，别把考了零分的同学漏掉。

**换一科试试** [C 指针](https://sirizhao.github.io/code-trail/learn/c/) · [C++ 引用](https://sirizhao.github.io/code-trail/learn/cpp/) · [Java 集合](https://sirizhao.github.io/code-trail/learn/java/) · [SQL 左连接](https://sirizhao.github.io/code-trail/learn/sql/) · [数据结构](https://sirizhao.github.io/code-trail/learn/dsa/)

## 顺序排对了，为什么只有 7 分？

把 7 插进顺序表 `[3, 5, 8, 9, 12]` 的下标 2。最后一行写对能拿 4 分，另外 6 分要看你先挪了谁、一共挪了几个。下面是一次真实作答。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-insert"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: reduce), (min-width: 768px) and (max-width: 899px) and (prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-compact-zh.png"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-zh.png"><source media="(max-width: 640px), (min-width: 768px) and (max-width: 899px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-compact-zh.gif"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-zh.gif" width="100%" alt="顺序表插入实录。把移动次数从 5 改成 3，得分从 7 分变为 10 分。点开做同一道题"></picture></a>

**[自己做一遍](https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-insert)** · [试试树的三种遍历](https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-traversal) · [回到错题本](https://sirizhao.github.io/code-trail/?lang=zh#/review?tab=mistakes)

<details>
<summary>查看图文讲解和得分变化</summary>

第一次填了 5 次移动，第二步得 0 分。下标 0 和 1 的元素不用动，只有 12、9、8 依次向右挪。把 5 改成 3，另外两步原样保留，重新提交从 **7/10** 变成 **10/10**，这一题随即移出错题本。

[看第 2 步的批改截图](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-zh.png) · [读顺序表所在章节](https://sirizhao.github.io/code-trail/?lang=zh#/courses/dsa-1)

</details>

## 这周在学什么？

[课程目录](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md)覆盖 41 门课、944 章。可以先挑一道和作业相似的题。全站共 **3,064 道独立练习**，同一题的多种语言写法只算一次。

| 先自测 | 再练一道 | 做整卷 |
| --- | --- | --- |
| [C 指针](https://sirizhao.github.io/code-trail/learn/c/) | [交换两个数](https://sirizhao.github.io/code-trail/?lang=zh#/practice/orig-pointer-swap) | [期中 A](https://sirizhao.github.io/code-trail/?lang=zh#/exams/c?paper=c.mid-a) |
| [Python 字典](https://sirizhao.github.io/code-trail/learn/python/) | [补考登记里的零分](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-python-attempts) | [期中 A](https://sirizhao.github.io/code-trail/?lang=zh#/exams/python?paper=python.mid-a) |
| [C++ 引用](https://sirizhao.github.io/code-trail/learn/cpp/) | [给及格名单盖章](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-cpp-counters) | [期末 B](https://sirizhao.github.io/code-trail/?lang=zh#/exams/cpp?paper=cpp.end-b) |
| [Java 集合](https://sirizhao.github.io/code-trail/learn/java/) | [按学号退课](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-java-unregister) | [期末 A](https://sirizhao.github.io/code-trail/?lang=zh#/exams/java?paper=java.end-a) |
| [SQL 连接](https://sirizhao.github.io/code-trail/learn/sql/) | [教室预约冲突](https://sirizhao.github.io/code-trail/?lang=zh#/practice/sql-rooms-clashes) | [期中 B](https://sirizhao.github.io/code-trail/?lang=zh#/exams/sql?paper=sql.mid-b) |
| [数据结构](https://sirizhao.github.io/code-trail/learn/dsa/) | [三种树遍历](https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-traversal) | [期末 A](https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?paper=dsa.end-a) |
| [JavaScript](https://sirizhao.github.io/code-trail/learn/javascript/) | [零分钟算提交吗](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-javascript-duration) | [期中 B](https://sirizhao.github.io/code-trail/?lang=zh#/exams/javascript?paper=javascript.mid-b) |
| [CSS 盒模型](https://sirizhao.github.io/code-trail/learn/css/) | [给表格隔行上色](https://sirizhao.github.io/code-trail/?lang=zh#/practice/css-lab-campus-stripes) | [期末 B](https://sirizhao.github.io/code-trail/?lang=zh#/exams/css?paper=css.end-b) |
| [R 缺失值](https://sirizhao.github.io/code-trail/learn/r/) | [累计读数遇到缺测](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-r-gaps) | [期末 A](https://sirizhao.github.io/code-trail/?lang=zh#/exams/r?paper=r.end-a) |

<details>
<summary><strong>展开全部 41 门课，点科目做一分钟自测</strong></summary>

**浏览器内运行** [C](https://sirizhao.github.io/code-trail/learn/c/) · [C++](https://sirizhao.github.io/code-trail/learn/cpp/) · [Python](https://sirizhao.github.io/code-trail/learn/python/) · [JavaScript](https://sirizhao.github.io/code-trail/learn/javascript/) · [TypeScript](https://sirizhao.github.io/code-trail/learn/typescript/) · [Ruby](https://sirizhao.github.io/code-trail/learn/ruby/) · [PHP](https://sirizhao.github.io/code-trail/learn/php/) · [SQL](https://sirizhao.github.io/code-trail/learn/sql/)

**网页实作与算法** [HTML](https://sirizhao.github.io/code-trail/learn/html/) · [CSS](https://sirizhao.github.io/code-trail/learn/css/) · [数据结构](https://sirizhao.github.io/code-trail/learn/dsa/)

**在线运行 · B 到 H** [Bash](https://sirizhao.github.io/code-trail/learn/bash/) · [Clojure](https://sirizhao.github.io/code-trail/learn/clojure/) · [COBOL](https://sirizhao.github.io/code-trail/learn/cobol/) · [C#](https://sirizhao.github.io/code-trail/learn/csharp/) · [D](https://sirizhao.github.io/code-trail/learn/d/) · [Dart](https://sirizhao.github.io/code-trail/learn/dart/) · [Elixir](https://sirizhao.github.io/code-trail/learn/elixir/) · [Erlang](https://sirizhao.github.io/code-trail/learn/erlang/) · [Fortran](https://sirizhao.github.io/code-trail/learn/fortran/) · [F#](https://sirizhao.github.io/code-trail/learn/fsharp/) · [Go](https://sirizhao.github.io/code-trail/learn/go/) · [Groovy](https://sirizhao.github.io/code-trail/learn/groovy/) · [Haskell](https://sirizhao.github.io/code-trail/learn/haskell/)

**在线运行 · J 到 Z** [Java](https://sirizhao.github.io/code-trail/learn/java/) · [Julia](https://sirizhao.github.io/code-trail/learn/julia/) · [Kotlin](https://sirizhao.github.io/code-trail/learn/kotlin/) · [Common Lisp](https://sirizhao.github.io/code-trail/learn/lisp/) · [Lua](https://sirizhao.github.io/code-trail/learn/lua/) · [Nim](https://sirizhao.github.io/code-trail/learn/nim/) · [Objective-C](https://sirizhao.github.io/code-trail/learn/objc/) · [OCaml](https://sirizhao.github.io/code-trail/learn/ocaml/) · [GNU Octave](https://sirizhao.github.io/code-trail/learn/octave/) · [Pascal](https://sirizhao.github.io/code-trail/learn/pascal/) · [Perl](https://sirizhao.github.io/code-trail/learn/perl/) · [R](https://sirizhao.github.io/code-trail/learn/r/) · [Rust](https://sirizhao.github.io/code-trail/learn/rust/) · [Scala](https://sirizhao.github.io/code-trail/learn/scala/) · [Swift](https://sirizhao.github.io/code-trail/learn/swift/) · [Visual Basic .NET](https://sirizhao.github.io/code-trail/learn/vb/) · [Zig](https://sirizhao.github.io/code-trail/learn/zig/)

自测无需发送程序。在线运行代码需要额外确认，第三方服务可能不可用。

</details>

### 想先跑一段代码？

[一份名单，两个版本](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-python-roster-copy)里有两组同学。复制名单，把第一组最后一人调到第二组开头。打印新旧两份名单时，原件也跟着变了吗？

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-python-roster-copy"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/lab-zh.png" width="100%" alt="Python 双份名单上机题。深色编辑器显示参考写法和通过的本地测试"></a>

[打开这道 Python 上机题](https://sirizhao.github.io/code-trail/?lang=zh#/practice/lab-python-roster-copy) · [查找教室预约冲突](https://sirizhao.github.io/code-trail/?lang=zh#/practice/sql-rooms-clashes) · [给实验表隔行上色](https://sirizhao.github.io/code-trail/?lang=zh#/practice/css-lab-campus-stripes)

第一次上机？跟着[十分钟导览](https://github.com/SiriZhao/code-trail/blob/showcase/start-zh.md)把一份只通过 5 组测试的程序改到 8 组全过。想每周接着练，可以选[12 套计划](https://sirizhao.github.io/code-trail/?lang=zh#/plans)中的 [C 语言十二讲](https://sirizhao.github.io/code-trail/?lang=zh#/plans/c?language=c)或[校园数据库十二周](https://sirizhao.github.io/code-trail/?lang=zh#/plans/sql-campus?language=sql)。

## 下次打开，怎么接着学？

**每天有一小段空闲**　[开始 Python 第一周](https://sirizhao.github.io/code-trail/?lang=zh#/plans/first-week?language=python)，每天读一节、填一个空、写两道小程序。可以分几次完成。[按天打开 21 道题](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/week.md) · [选择其他计划](https://sirizhao.github.io/code-trail/?lang=zh#/plans)

**刚上完一节课**　[按章节找课程](https://sirizhao.github.io/code-trail/?lang=zh#/courses)，再去[题库](https://sirizhao.github.io/code-trail/?lang=zh#/bank)选本周学的内容。要上机可以试 [C++ 向量](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/cpp.md)、[JavaScript 数组](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/javascript.md)、[SQL 查名单](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/sql.md) 或 [HTML 和 CSS](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/web.md)。只带了手机也可以做 [Java 集合推演](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/java.md)。

**总在同一个地方错**　提交出错的题从[错题本](https://sirizhao.github.io/code-trail/?lang=zh#/review?tab=mistakes)重做，完整通过后会移出。想留到考前再看，就点 **收藏** 或 **标记复习**。[我的收藏](https://sirizhao.github.io/code-trail/?lang=zh#/review?tab=star) · [怎么写一条有用的错题笔记](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/review.md)

## 期中期末，跟着做一次完整模拟考试

1. [按课程挑卷](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md)。想练过程分，可以打开[数据结构期中 A 卷](https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?paper=dsa.mid-a)。共 10 题、100 分，选 45 分钟或不计时，再点 **开始答题**。
2. 能答几步就先答几步。不确定的点 **标记**。离开前先 **暂停**，回来点 **继续答题**。只关网页，倒计时仍会继续。时间到后不能修改，记得交卷。
3. 点 **交卷** 查看遗漏，准备好再点 **确认交卷并批改**。先挑一个丢分步骤，读解析，隔天再做。

<details>
<summary><strong>只答对一个小步骤，能得分吗？</strong></summary>

可以。这次演示只在第 1 题第 1 步填了 `12`，其余留空，整卷得到 **3/100**。第 1 题的三步分别值 3、3、4 分。想只练这一题，打开[单题推演](https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?task=pen-dsa-insert)，不会占用整卷计时。

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/exams/dsa?paper=dsa.mid-a"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/graded-zh.png" width="100%" alt="数据结构期中 A 卷批改实例。只答对第一个小步骤，获得 3 分"></a>

[开始前](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/timer-zh.png) · [交卷前核对](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/check-zh.png) · [详读模拟考试教程](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/exam.md)

</details>

## 考前做一套，课上发一张

**[Python 期中 A 卷](https://sirizhao.github.io/code-trail/?lang=zh#/exams/python?paper=python.mid-a)** 有 8 题、100 分。刚才的零分判断也在里面。可以计时 60 分钟，也可以不限时。交卷后看每一步的得分，再从错题本重练。

<details>
<summary>预览试卷结构和手机选卷界面</summary>

<a href="https://sirizhao.github.io/code-trail/?lang=zh#/exams/python?paper=python.mid-a"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/exam-zh.png" width="100%" alt="Python 期中 A 卷的题型、分值和计时选项"></a>

<p align="center"><a href="https://sirizhao.github.io/code-trail/?lang=zh#/exams/python"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/mobile-zh.png" width="318" alt="在手机上选 Python 模拟卷"></a></p>

</details>

| 用途 | 中文 | English |
| --- | --- | --- |
| 一张 A4 剪成 6 张随堂自测卡 | [题卡 PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/cards-zh.pdf) | [Quiz cards](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/cards-en.pdf) |
| 41 科各一页，带可点击目录 | [练习册 PDF](https://sirizhao.github.io/code-trail/worksheets/zh.pdf) | [Workbook](https://sirizhao.github.io/code-trail/worksheets/en.pdf) |
| 166 套空白模拟卷，按科打印 | [中文卷 ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0/code-trail-v2.2.0-exams-zh.zip) | [Exams ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0/code-trail-v2.2.0-exams-en.zip) |

把[猜输出挑战图](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/quiz-zh.png)发到班群，或在教室贴一张[选科海报](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/poster-zh.png)。题卡可以直接点选答案，打印后扫码做题。试卷 ZIP 解压后打开 `index.html` 选卷。

[打开学习台](https://sirizhao.github.io/code-trail/?lang=zh) · [按科挑一套卷](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-zh.md) · [课堂活动和实机截图](https://github.com/SiriZhao/code-trail/blob/showcase/start-zh.md)

## 给同学和老师的资料架

**[打开 18 个主题的新手指南](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/index.md)** · [41 科自测卡和答案入口](https://github.com/SiriZhao/code-trail/blob/showcase/cards-zh.md) · [十分钟与一节课的活动安排](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/teach.md)

| 直接取用 | 中文 | English |
| --- | --- | --- |
| 8 页手写实验册 | [打开 PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-zh.pdf) | [Lab book](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-en.pdf) |
| 每科一张自测图 | [选科取图](https://github.com/SiriZhao/code-trail/blob/showcase/cards-zh.md) | [Cards](https://github.com/SiriZhao/code-trail/blob/showcase/cards-en.md) |
| 63 份课堂资料 | [打包下载](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/kits/codetrail-starter-zh.zip) | [Starter kit](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/kits/codetrail-starter-en.zip) |

压缩包里有 41 张自测卡、18 张主题图、2 张海报和 2 份 PDF。点开题卡对应的科目，先自己猜，再选答案读讲解。上课时可以先让同学各写一个答案，再一起扫码验证。

[发一张第一课分享图](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/first-program-zh.png) · [Python 小挑战](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/cards/zh/python-zh.png) · [SQL 小挑战](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/cards/zh/sql-zh.png) · [数据结构小挑战](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/cards/zh/dsa-zh.png)

## 开始前常问的几件事

<details>
<summary><strong>看不懂英文提示，或运行时突然报错，怎么办？</strong></summary>

点页面顶部的 **中文** 或 **EN** 切换语言，当前浏览器的进度共用。出现编译错误时，先读第一条提示，也检查上一行的引号、括号和分号。出现答案不匹配时，先复制第一组失败输入，改一处，再用同一组数据运行。

[常用词对照](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/terms.md) · [图解三种常见错误](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/debugging.md) · [站内帮助](https://sirizhao.github.io/code-trail/?lang=zh#/help)

</details>

<details>
<summary><strong>怎么把手机上的草稿带到电脑？</strong></summary>

1. 在原设备打开[设置](https://sirizhao.github.io/code-trail/?lang=zh#/settings)，点 **导出记录**，找到下载的 `codetrail-progress.json`。文件可能包含代码草稿，请自己保管。
2. 将文件传给自己的电脑。如果新浏览器里也有记录，先单独导出一份备份。
3. 到新浏览器的设置点 **导入记录**。确认后会**替换当前记录**，不确定就先取消。导入后打开一条收藏或草稿核对。

[看手机上的两个按钮](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/mobile-backup-zh.png) · [换设备完整教程](https://github.com/SiriZhao/code-trail/blob/showcase/guides/zh/mobile.md)

</details>

## 使用与下载

**代码在哪儿运行？** C、C++、Python、JavaScript、TypeScript、Ruby、PHP 和 SQL 在浏览器内运行，HTML 和 CSS 可直接预览。另 30 门语言需要第三方服务，只有确认后才会发送代码和输入。服务可能不可用，也可能保留提交，请勿输入个人资料。

**换设备怎么接着练？** 进度保存在当前浏览器。换设备、域名或端口前，在设置里导出记录，再到新环境导入。答案和评分规则可以在浏览器查看，模拟卷用于自测，本机成绩不能证明考试身份。

<details>
<summary><strong>下载 2.2.0 正式版，在本机打开学习台</strong></summary>

1. 下载[站点 ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0/code-trail-v2.2.0-pages.zip)，用 [SHA256SUMS](https://github.com/SiriZhao/code-trail/blob/main/SHA256SUMS) 核对文件，也可以按[站点清单](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0/code-trail-v2.2.0-pages.json)逐项验证。
2. 解压到空的 `code-trail/` 目录，确认目录下直接有 `index.html`。在它的上一级目录运行 `python -m http.server 8000 --bind 127.0.0.1`。
3. 打开[本机学习台](http://127.0.0.1:8000/code-trail/)。直接双击 HTML 无法加载模块。GitHub 自动生成的 Source code 压缩包仅含发行说明、校验文件和部署流程。

</details>

此仓库用于产品发行和反馈。完整开发工程在私有仓库维护，浏览器收到的程序和教材仍可查看。旧版 v2.0.0 和 v2.1.0 的既有许可不变。纠错时请附上题号、界面语言、浏览器版本与复现步骤，隐去个人信息。

[正式版与下载](https://github.com/SiriZhao/code-trail/releases/tag/v2.2.0) · [问题反馈](https://github.com/SiriZhao/code-trail/issues) · [反馈指南](https://github.com/SiriZhao/code-trail/blob/main/CONTRIBUTING.md) · [MIT 许可](https://github.com/SiriZhao/code-trail/blob/main/LICENSE) · [第三方声明](https://github.com/SiriZhao/code-trail/blob/main/THIRD_PARTY.txt) · [English](https://github.com/SiriZhao/code-trail/blob/showcase/README.md)
