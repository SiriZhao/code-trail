<h1 align="center"><a href="https://sirizhao.github.io/code-trail/learn/en/"><picture><source media="(max-width: 640px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/compact-en.png"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/cover-en.png" width="100%" alt="CodeTrail · Practice coding and try a full exam. Choose a subject, no sign-up needed."></picture></a></h1>

<p align="center">
  <a href="https://sirizhao.github.io/code-trail/learn/en/"><strong>Try one</strong></a> ·
  <a href="https://sirizhao.github.io/code-trail/?lang=en#/bank">Labs</a> ·
  <a href="https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md">Exams</a> ·
  <a href="https://github.com/SiriZhao/code-trail/blob/showcase/start-en.md">Tour</a> ·
  <a href="https://github.com/SiriZhao/code-trail"><strong>中文</strong></a>
</p>

**CodeTrail (码途)** is a free place to practice programming in your browser. Read a short lesson, change a line of code and see what happens. When an exam is coming up, try a timed paper and find out exactly which step cost you points. **No account or installation needed.**

**[Try C](https://sirizhao.github.io/code-trail/?lang=en#/courses/chapter-1)** · [Try Python](https://sirizhao.github.io/code-trail/?lang=en#/practice/python-read-1) · [Guides](https://sirizhao.github.io/code-trail/guides/en/) · [Lab PDF](https://sirizhao.github.io/code-trail/guides/first-lab-en.pdf)

**[Print the 40-page handbook](https://github.com/SiriZhao/code-trail/blob/showcase/handbooks/README.md)** · [Pick a classroom card](https://github.com/SiriZhao/code-trail/blob/showcase/cards-en.md) · [Teach a ten-minute class](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/teach.md)

## Make it say hello

You can start without knowing how GitHub works. Open [lesson one](https://sirizhao.github.io/code-trail/?lang=en#/courses/chapter-1). There’s already a small C program in the box. **Your only job is to change one word.**

<a href="https://sirizhao.github.io/code-trail/?lang=en#/courses/chapter-1"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-compact-en.png"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-en.png"><source media="(max-width: 640px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-compact-en.gif"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/hello-en.gif" width="100%" alt="The first C lesson. Replace Hello with Hi, remove the first line break and reset the example. Click to try it."></picture></a>

1. Choose **Run example**. You’ll see `Hello!` and `Welcome!` on separate lines. The text a program displays is called its **output**.
2. Find the first `Hello!` in the code. Change just `Hello` to `Hi`. Keep the quotes, the exclamation point and the `\n`. Run it again. The first line now says `Hi!`.
3. What would happen if you deleted the `\n` after `Hi!`? Make a guess, then try it. Choose **Reset example** and run it to start over.

<details>
<summary><strong>Check your prediction and read a line of C</strong></summary>

~~~c
printf("Hi!\n");
~~~

`printf` displays the text inside the quotes. The `\n` starts a new line. Take it out and the greetings run together as `Hi!Welcome!`. The `;` tells C where this instruction ends.

**A little challenge**　Make the first line say `Good morning!` without changing the second one. [Before](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/course-original-en.png) · [After editing](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/course-hi-en.png)

</details>

**[Try it yourself](https://sirizhao.github.io/code-trail/?lang=en#/courses/chapter-1)** · [Follow the illustrated lesson](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/first-program.md) · [Pick a first language](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/choose.md) · [English and Chinese glossary](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/terms.md)

## It ran. Why didn’t it pass?

Open [Hello, C·Path!](https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-hello-world). The exercise asks you to display a particular greeting. **Leave the input box empty.** Try the starter code first.

| Button | When to use it |
| --- | --- |
| **Run** | See what your code prints |
| **Run examples** | Check the examples in the question |
| **Submit tests** | Check every case and record the attempt |

A program can run perfectly well and say the wrong thing. The starter prints `Hello, C!`. The exercise asks for `Hello, C·Path!`. Count from the first letter, including the comma and the space. **What’s different at character nine?**

<details>
<summary><strong>I found the difference. How do I get from 0/1 to 1/1?</strong></summary>

Inside the quotes, replace `Hello, C!` with `Hello, C·Path!`. Keep the final `\n`. You can copy the middle dot `·` from the question. Choose **Run examples**, then **Submit tests**. A score of **1/1** means you passed the test.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-hello-world"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/c-mistake-en.png" width="100%" alt="The first submission. Line 1, column 9 expected a middle dot but got an exclamation point"></a>

[See the passing attempt](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/c-solved-en.png) · [Add two numbers](https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-sum-two-integers) · [Work through both C problems](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/c.md)

</details>

**On a phone**, read **Problem**, switch to **Code** to edit and scroll down to **Custom input** when the task needs data. After a run, check **Results**. Tap **Code** to make another change. [See the phone controls](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/mobile.md)

## Prefer Python? Count passengers at two stops

Eight people get on a bus, then five more. How can you make the computer tell you how many people got on altogether?

1. Open [Unpack a line](https://sirizhao.github.io/code-trail/?lang=en#/practice/python-read-1). Pick `split` and choose **Check answer**. It separates a line of text into pieces. The program turns the pieces into integers so it can add them.
2. Open [Two stops](https://sirizhao.github.io/code-trail/?lang=en#/practice/python-join). The exercise reads the numbers for you and keeps them in a list called `a`. Picture a row of boxes numbered from zero. `a[0]` holds the first count and `a[1]` the second.
3. Find this small section in the editor. Replace only the line that says `return 0` with the second line below, including four leading spaces. The word `return` hands your answer back to the exercise.

~~~python
def solve(a):
    return a[0] + a[1]
~~~

Type `8 5` with a space into **Custom input**. Choose **Run** and look for `13`. Try `0 9` next. You should get `9`. Now choose **Run examples** for two cases and **Submit tests** for all six.

<details>
<summary><strong>I got 13. Why did only one of six tests pass?</strong></summary>

A fixed `return 13` gives the same answer on every bus ride. The second test, `0 9`, catches it. Add the two counts instead and all six cases pass.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/python-join"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/python-join-en.png" width="100%" alt="Returning 13 passes only one case. The second case expects 9 and gets 13"></a>

[One run](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/py-run-en.png) · [Both examples](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/py-examples-en.png) · [All six tests](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/py-solved-en.png)

</details>

**[Try your own numbers](https://sirizhao.github.io/code-trail/?lang=en#/practice/python-join)** · [Python walkthrough](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/python.md) · [Debug a failed test](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/debugging.md) · [Plan your first week](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/week.md)

## Will Python turn a zero into -1?

Student `a` scored zero. Student `c` has no entry yet. What will this print? **Pick an answer to see why.**

~~~python
marks = {"a": 0,
         "b": None}
x = marks.get("a", -1)
y = marks.get("c", -1)
print(x, y)
~~~

<p align="center"><a href="https://sirizhao.github.io/code-trail/learn/en/python/#pick-a"><picture><source media="(max-width: 640px), (min-width: 768px) and (max-width: 859px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/choice-a.png"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/answer-a.png" width="31%" alt="A -1 -1"></picture></a> <a href="https://sirizhao.github.io/code-trail/learn/en/python/#pick-b"><picture><source media="(max-width: 640px), (min-width: 768px) and (max-width: 859px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/choice-b.png"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/answer-b.png" width="31%" alt="B 0 -1"></picture></a> <a href="https://sirizhao.github.io/code-trail/learn/en/python/#pick-c"><picture><source media="(max-width: 640px), (min-width: 768px) and (max-width: 859px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/choice-c.png"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/answer-c.png" width="31%" alt="C 0 None"></picture></a></p>

Would `marks["a"] or -1` give the same result? [Trace all three lines](https://sirizhao.github.io/code-trail/?lang=en#/exams/python?task=pen-python-truth), then [write a grade tracker](https://sirizhao.github.io/code-trail/?lang=en#/practice/lab-python-attempts) that keeps a zero on a resit.

**Try another subject** [C pointers](https://sirizhao.github.io/code-trail/learn/en/c/) · [C++ references](https://sirizhao.github.io/code-trail/learn/en/cpp/) · [Java lists](https://sirizhao.github.io/code-trail/learn/en/java/) · [SQL joins](https://sirizhao.github.io/code-trail/learn/en/sql/) · [Data structures](https://sirizhao.github.io/code-trail/learn/en/dsa/)

## The list is right. Why only 7 out of 10?

Insert 7 at index 2 in `[3, 5, 8, 9, 12]`. The final list earns four points. The other six come from identifying which value moves first and how many values shift. Watch a real attempt.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?task=pen-dsa-insert"><picture><source media="(max-width: 640px) and (prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-compact-en.png"><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-en.png"><source media="(max-width: 640px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-compact-en.gif"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-en.gif" width="100%" alt="Real attempt. Changing five shifts to three brings the score from 7 to 10. Open the same question."></picture></a>

**[Try the insertion](https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?task=pen-dsa-insert)** · [Trace three tree traversals](https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?task=pen-dsa-traversal) · [Review mistakes](https://sirizhao.github.io/code-trail/?lang=en#/review?tab=mistakes)

<details>
<summary>Read the scoring breakdown</summary>

The first attempt counted five shifts, losing the three points for step two. The entries at indices 0 and 1 stay where they are. Only 12, 9 and 8 move right. Changing that one answer from 5 to 3 brings the score from **7/10 to 10/10** and clears the problem from Mistakes.

[See the marked answer](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/steps-en.png) · [Open the chapter on arrays](https://sirizhao.github.io/code-trail/?lang=en#/courses/dsa-1)

</details>

## What are you studying this week?

[Browse 41 subjects and 944 lessons](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md) or try one of these labs. The **3,064 exercises** count each problem once, even if you can solve it in several languages.

| Start | Lab | Exam |
| --- | --- | --- |
| [C](https://sirizhao.github.io/code-trail/learn/en/c/) | [Swap values](https://sirizhao.github.io/code-trail/?lang=en#/practice/orig-pointer-swap) | [Midterm A](https://sirizhao.github.io/code-trail/?lang=en#/exams/c?paper=c.mid-a) |
| [Python](https://sirizhao.github.io/code-trail/learn/en/python/) | [Resit scores](https://sirizhao.github.io/code-trail/?lang=en#/practice/lab-python-attempts) | [Midterm A](https://sirizhao.github.io/code-trail/?lang=en#/exams/python?paper=python.mid-a) |
| [C++](https://sirizhao.github.io/code-trail/learn/en/cpp/) | [Mark passes](https://sirizhao.github.io/code-trail/?lang=en#/practice/lab-cpp-counters) | [Final B](https://sirizhao.github.io/code-trail/?lang=en#/exams/cpp?paper=cpp.end-b) |
| [Java](https://sirizhao.github.io/code-trail/learn/en/java/) | [Drop a course](https://sirizhao.github.io/code-trail/?lang=en#/practice/lab-java-unregister) | [Final A](https://sirizhao.github.io/code-trail/?lang=en#/exams/java?paper=java.end-a) |
| [SQL](https://sirizhao.github.io/code-trail/learn/en/sql/) | [Room clashes](https://sirizhao.github.io/code-trail/?lang=en#/practice/sql-rooms-clashes) | [Midterm B](https://sirizhao.github.io/code-trail/?lang=en#/exams/sql?paper=sql.mid-b) |
| [DSA](https://sirizhao.github.io/code-trail/learn/en/dsa/) | [Tree walks](https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?task=pen-dsa-traversal) | [Final A](https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?paper=dsa.end-a) |
| [JS](https://sirizhao.github.io/code-trail/learn/en/javascript/) | [Zero time](https://sirizhao.github.io/code-trail/?lang=en#/practice/lab-javascript-duration) | [Midterm B](https://sirizhao.github.io/code-trail/?lang=en#/exams/javascript?paper=javascript.mid-b) |
| [CSS](https://sirizhao.github.io/code-trail/learn/en/css/) | [Stripe a table](https://sirizhao.github.io/code-trail/?lang=en#/practice/css-lab-campus-stripes) | [Final B](https://sirizhao.github.io/code-trail/?lang=en#/exams/css?paper=css.end-b) |
| [R](https://sirizhao.github.io/code-trail/learn/en/r/) | [Missing data](https://sirizhao.github.io/code-trail/?lang=en#/practice/lab-r-gaps) | [Final A](https://sirizhao.github.io/code-trail/?lang=en#/exams/r?paper=r.end-a) |

<details>
<summary><strong>All 41 subjects · Pick a one-minute warm-up</strong></summary>

**In-browser runtimes** [C](https://sirizhao.github.io/code-trail/learn/en/c/) · [C++](https://sirizhao.github.io/code-trail/learn/en/cpp/) · [Python](https://sirizhao.github.io/code-trail/learn/en/python/) · [JavaScript](https://sirizhao.github.io/code-trail/learn/en/javascript/) · [TypeScript](https://sirizhao.github.io/code-trail/learn/en/typescript/) · [Ruby](https://sirizhao.github.io/code-trail/learn/en/ruby/) · [PHP](https://sirizhao.github.io/code-trail/learn/en/php/) · [SQL](https://sirizhao.github.io/code-trail/learn/en/sql/)

**Web labs and algorithms** [HTML](https://sirizhao.github.io/code-trail/learn/en/html/) · [CSS](https://sirizhao.github.io/code-trail/learn/en/css/) · [Data structures](https://sirizhao.github.io/code-trail/learn/en/dsa/)

**Online runners · B to H** [Bash](https://sirizhao.github.io/code-trail/learn/en/bash/) · [Clojure](https://sirizhao.github.io/code-trail/learn/en/clojure/) · [COBOL](https://sirizhao.github.io/code-trail/learn/en/cobol/) · [C#](https://sirizhao.github.io/code-trail/learn/en/csharp/) · [D](https://sirizhao.github.io/code-trail/learn/en/d/) · [Dart](https://sirizhao.github.io/code-trail/learn/en/dart/) · [Elixir](https://sirizhao.github.io/code-trail/learn/en/elixir/) · [Erlang](https://sirizhao.github.io/code-trail/learn/en/erlang/) · [Fortran](https://sirizhao.github.io/code-trail/learn/en/fortran/) · [F#](https://sirizhao.github.io/code-trail/learn/en/fsharp/) · [Go](https://sirizhao.github.io/code-trail/learn/en/go/) · [Groovy](https://sirizhao.github.io/code-trail/learn/en/groovy/) · [Haskell](https://sirizhao.github.io/code-trail/learn/en/haskell/)

**Online runners · J to Z** [Java](https://sirizhao.github.io/code-trail/learn/en/java/) · [Julia](https://sirizhao.github.io/code-trail/learn/en/julia/) · [Kotlin](https://sirizhao.github.io/code-trail/learn/en/kotlin/) · [Common Lisp](https://sirizhao.github.io/code-trail/learn/en/lisp/) · [Lua](https://sirizhao.github.io/code-trail/learn/en/lua/) · [Nim](https://sirizhao.github.io/code-trail/learn/en/nim/) · [Objective-C](https://sirizhao.github.io/code-trail/learn/en/objc/) · [OCaml](https://sirizhao.github.io/code-trail/learn/en/ocaml/) · [GNU Octave](https://sirizhao.github.io/code-trail/learn/en/octave/) · [Pascal](https://sirizhao.github.io/code-trail/learn/en/pascal/) · [Perl](https://sirizhao.github.io/code-trail/learn/en/perl/) · [R](https://sirizhao.github.io/code-trail/learn/en/r/) · [Rust](https://sirizhao.github.io/code-trail/learn/en/rust/) · [Scala](https://sirizhao.github.io/code-trail/learn/en/scala/) · [Swift](https://sirizhao.github.io/code-trail/learn/en/swift/) · [Visual Basic .NET](https://sirizhao.github.io/code-trail/learn/en/vb/) · [Zig](https://sirizhao.github.io/code-trail/learn/en/zig/)

Warm-ups do not send code. Online execution requires confirmation and depends on service availability.

</details>

### Ready to run some code?

[Copy a class roster](https://sirizhao.github.io/code-trail/?lang=en#/practice/lab-python-roster-copy) with two groups. Move the last student in group one to the front of group two. When you print both rosters, has the original changed too?

<a href="https://sirizhao.github.io/code-trail/?lang=en#/practice/lab-python-roster-copy"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/lab-en.png" width="100%" alt="The Python roster lab in dark mode with a sample solution and local test results"></a>

[Open the Python lab](https://sirizhao.github.io/code-trail/?lang=en#/practice/lab-python-roster-copy) · [Find room conflicts with SQL](https://sirizhao.github.io/code-trail/?lang=en#/practice/sql-rooms-clashes) · [Stripe a table with CSS](https://sirizhao.github.io/code-trail/?lang=en#/practice/css-lab-campus-stripes)

New to programming? [Take the ten-minute tour](https://github.com/SiriZhao/code-trail/blob/showcase/start-en.md) to get a program from five passing tests to all eight. For a longer course, try [C in twelve lessons](https://sirizhao.github.io/code-trail/?lang=en#/plans/c?language=c), [campus SQL](https://sirizhao.github.io/code-trail/?lang=en#/plans/sql-campus?language=sql) or [browse all 12 study plans](https://sirizhao.github.io/code-trail/?lang=en#/plans).

## What can I do when I come back?

**If you have a little time each day**, [start your first week of Python](https://sirizhao.github.io/code-trail/?lang=en#/plans/first-week?language=python). Read a lesson, fill in one gap and solve two small problems a day. You can split a day into shorter sessions. [Open the 21 exercises by day](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/week.md) · [Find another plan](https://sirizhao.github.io/code-trail/?lang=en#/plans)

**If you just got out of class**, find [today’s chapter](https://sirizhao.github.io/code-trail/?lang=en#/courses) or [browse exercises](https://sirizhao.github.io/code-trail/?lang=en#/bank). Try [C++ vectors](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/cpp.md), [JavaScript arrays](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/javascript.md), [a SQL class list](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/sql.md) or [HTML and CSS](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/web.md). On the bus? Trace [a Java list](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/java.md) on your phone.

**If you keep missing the same step**, reopen a failed submission in [Mistakes](https://sirizhao.github.io/code-trail/?lang=en#/review?tab=mistakes). A full pass clears it from that list. Choose **Save** or **Mark for review** to keep it handy. [Saved problems](https://sirizhao.github.io/code-trail/?lang=en#/review?tab=star) · [Write a useful practice note](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/review.md)

## Sit a practice exam from start to finish

1. [Choose a paper](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md). To see how partial credit works, open [Data structures Midterm A](https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?paper=dsa.mid-a). There are ten problems worth 100 points in total. Pick **45 minutes** or **Untimed**, then **Start exam**.
2. Answer the steps you know and **Flag** any you want to revisit. Use **Pause** before you leave and **Resume exam** when you return. Closing the tab alone leaves the clock running. Once time runs out, answers lock. You still need to submit.
3. Choose **Submit exam** to check for blanks. When ready, choose **Submit and grade**. Read one explanation for a missed step and try it again tomorrow.

<details>
<summary><strong>Can I earn points for just one step?</strong></summary>

Yes. In this trial we answered `12` for the first step of problem 1 and left everything else blank. The score was **3/100**. Its three steps are worth 3, 3 and 4 points. To practice just that problem, [open the trace](https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?task=pen-dsa-insert) without starting the exam.

<a href="https://sirizhao.github.io/code-trail/?lang=en#/exams/dsa?paper=dsa.mid-a"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/graded-en.png" width="100%" alt="Data structures Midterm A with three points for the first step alone"></a>

[Timer](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/timer-en.png) · [Before you submit](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/check-en.png) · [Read the exam walkthrough](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/exam.md)

</details>

## Take a mock exam or teach a class

[Python Midterm A](https://sirizhao.github.io/code-trail/?lang=en#/exams/python?paper=python.mid-a) has eight questions worth 100 points, including the zero-score puzzle above. Set a 60-minute timer or work at your own pace. Submit to see the breakdown, then try the questions you missed again.

<details>
<summary>Preview the paper and mobile exam picker</summary>

<a href="https://sirizhao.github.io/code-trail/?lang=en#/exams/python?paper=python.mid-a"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/exam-en.png" width="100%" alt="Python Midterm A with points, question types and timing options"></a>

<p align="center"><a href="https://sirizhao.github.io/code-trail/?lang=en#/exams/python"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/mobile-en.png" width="318" alt="Choose a Python mock exam on a phone"></a></p>

</details>

| For class or study | English | 中文 |
| --- | --- | --- |
| Six cut-out quizzes on one A4 sheet | [Quiz cards](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/cards-en.pdf) | [题卡 PDF](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/cards-zh.pdf) |
| One page per subject with a linked index | [Workbook](https://sirizhao.github.io/code-trail/worksheets/en.pdf) | [练习册 PDF](https://sirizhao.github.io/code-trail/worksheets/zh.pdf) |
| 166 blank papers, ready to print | [Exams ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0/code-trail-v2.2.0-exams-en.zip) | [中文卷 ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0/code-trail-v2.2.0-exams-zh.zip) |

Share the [Python challenge](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/quiz-en.png) with a friend or put up a [course poster](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/poster-en.png). Click an answer in the quiz PDF or scan the QR code on a printed card. Extract the exam ZIP and open `index.html` to choose a paper.

[Open the study desk](https://sirizhao.github.io/code-trail/?lang=en) · [Find an exam](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md) · [Class activities and screenshots](https://github.com/SiriZhao/code-trail/blob/showcase/start-en.md)

## For study groups and teachers

**[Explore 18 beginner topics](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/index.md)** · [Quiz cards for 41 subjects](https://github.com/SiriZhao/code-trail/blob/showcase/cards-en.md) · [Teach a ten-minute warm-up or a full class](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/teach.md)

| Take it with you | English | 中文 |
| --- | --- | --- |
| 8 printable pages | [Lab book](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-en.pdf) | [实验册](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/first-lab-zh.pdf) |
| One quiz per subject | [Pick a card](https://github.com/SiriZhao/code-trail/blob/showcase/cards-en.md) | [选科取图](https://github.com/SiriZhao/code-trail/blob/showcase/cards-zh.md) |
| 63 classroom files | [Starter kit](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/kits/codetrail-starter-en.zip) | [整套下载](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/kits/codetrail-starter-zh.zip) |

Each kit includes 41 quiz cards, 18 topic images, two posters and two PDFs. Have students write down a prediction first. Then scan the code, choose an answer and compare explanations.

[Share lesson one](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/covers/first-program-en.png) · [Python quiz](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/cards/en/python-en.png) · [SQL quiz](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/cards/en/sql-en.png) · [Data structures quiz](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/cards/en/dsa-en.png)

## Before you go

<details>
<summary><strong>I don’t understand a message. What should I check?</strong></summary>

Use **中文** or **EN** at the top to switch languages. Both share your progress in this browser. For a compiler error, read the first message and check quotes, brackets and the previous line. For a wrong answer, copy the first failing input, change one thing and rerun it.

[Plain-language glossary](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/terms.md) · [Three common mistakes](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/debugging.md) · [Help](https://sirizhao.github.io/code-trail/?lang=en#/help)

</details>

<details>
<summary><strong>Can I take my phone drafts to my computer?</strong></summary>

1. Open [Settings](https://sirizhao.github.io/code-trail/?lang=en#/settings) on your phone, choose **Export progress** and find `codetrail-progress.json` in your downloads. This file can include your code. Keep it private.
2. Transfer the file to your own computer. If you have progress there, export it as a separate backup first.
3. Choose **Import progress** in the new browser. Confirming **replaces the current progress**. Cancel if you’re unsure. Open a saved exercise to check the restore.

[Find both buttons](https://raw.githubusercontent.com/SiriZhao/code-trail/6812ab0881e7daeb9a76f94e8ec4bd19dcf0a270/tutorial/mobile-backup-en.png) · [Full transfer guide](https://github.com/SiriZhao/code-trail/blob/showcase/guides/en/mobile.md)

</details>

## Running code and saving work

**Where does my code run?** C, C++, Python, JavaScript, TypeScript, Ruby, PHP and SQL run in your browser. HTML and CSS have live previews. The other 30 languages use third-party services. Code and input are sent only after you confirm. Services may be unavailable or retain submissions. Keep personal data out of your input.

**Switching devices?** Progress stays in your browser. Export it from Settings before switching device, domain or port, then import it in the new browser. Answers and grading rules are visible in the browser. These exams are for self-study. Local results cannot verify a student's identity.

<details>
<summary><strong>Download the 2.2.0 release and run it locally</strong></summary>

1. Download the [site ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0/code-trail-v2.2.0-pages.zip) and compare its hash with [SHA256SUMS](https://github.com/SiriZhao/code-trail/blob/main/SHA256SUMS). The [site manifest](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0/code-trail-v2.2.0-pages.json) lists individual file hashes.
2. Extract into an empty `code-trail/` folder with `index.html` directly inside it. In the parent directory, run `python -m http.server 8000 --bind 127.0.0.1`.
3. Open the [local study desk](http://127.0.0.1:8000/code-trail/?lang=en). Opening the HTML file directly will prevent modules from loading. GitHub's automatic Source code archives contain distribution notes, verification files and the deployment workflow.

</details>

CodeTrail distributes the static application here. The development project is maintained privately. Browser-delivered code and lessons remain inspectable. The original licenses for v2.0.0 and v2.1.0 still apply. When reporting a problem, include the question ID, interface language, browser version and steps to reproduce it. Leave out personal data.

[Release downloads](https://github.com/SiriZhao/code-trail/releases/tag/v2.2.0) · [Issues](https://github.com/SiriZhao/code-trail/issues) · [Feedback guide](https://github.com/SiriZhao/code-trail/blob/main/CONTRIBUTING.md) · [MIT license](https://github.com/SiriZhao/code-trail/blob/main/LICENSE) · [Third-party notices](https://github.com/SiriZhao/code-trail/blob/main/THIRD_PARTY.txt) · [简体中文](https://github.com/SiriZhao/code-trail)
