<h1 align="center"><a href="https://sirizhao.github.io/code-trail/learn/en/"><picture><source media="(max-width: 640px)" srcset="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/compact-en.png"><img src="https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/cover-en.png" width="100%" alt="CodeTrail · Practice coding and try a full exam. Choose a subject, no sign-up needed."></picture></a></h1>

<p align="center">
  <a href="https://sirizhao.github.io/code-trail/learn/en/"><strong>Try one</strong></a> ·
  <a href="https://sirizhao.github.io/code-trail/?lang=en#/bank">Labs</a> ·
  <a href="https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md">Exams</a> ·
  <a href="https://github.com/SiriZhao/code-trail/blob/showcase/start-en.md">Tour</a> ·
  <a href="https://github.com/SiriZhao/code-trail"><strong>中文</strong></a>
</p>

**CodeTrail** lets you run code, take timed mock exams and see where you lost points. It's free, with no sign-up. Switch between English and Chinese without losing your place.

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
| 166 blank papers, ready to print | [Exams ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0-rc.1/code-trail-v2.2.0-rc.1-exams-en.zip) | [中文卷 ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0-rc.1/code-trail-v2.2.0-rc.1-exams-zh.zip) |

Share the [Python challenge](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/quiz-en.png) with a friend or put up a [course poster](https://raw.githubusercontent.com/SiriZhao/code-trail/5801e40c31352136bc70ffd2e2fa5865a9e8caa3/media/poster-en.png). Click an answer in the quiz PDF or scan the QR code on a printed card. Extract the exam ZIP and open `index.html` to choose a paper.

[Open the study desk](https://sirizhao.github.io/code-trail/?lang=en) · [Find an exam](https://github.com/SiriZhao/code-trail/blob/showcase/subjects-en.md) · [Class activities and screenshots](https://github.com/SiriZhao/code-trail/blob/showcase/start-en.md)

## Running code and saving work

**Where does my code run?** C, C++, Python, JavaScript, TypeScript, Ruby, PHP and SQL run in your browser. HTML and CSS have live previews. The other 30 languages use third-party services. Code and input are sent only after you confirm. Services may be unavailable or retain submissions. Keep personal data out of your input.

**Switching devices?** Progress stays in your browser. Export it from Settings before switching device, domain or port, then import it in the new browser. Answers and grading rules are visible in the browser. These exams are for self-study. Local results cannot verify a student's identity.

<details>
<summary><strong>Download the 2.2.0-rc.1 prerelease and run it locally</strong></summary>

1. Download the [site ZIP](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0-rc.1/code-trail-v2.2.0-rc.1-pages.zip) and compare its hash with [SHA256SUMS](https://github.com/SiriZhao/code-trail/blob/main/SHA256SUMS). The [site manifest](https://github.com/SiriZhao/code-trail/releases/download/v2.2.0-rc.1/code-trail-v2.2.0-rc.1-pages.json) lists individual file hashes.
2. Extract into an empty `code-trail/` folder with `index.html` directly inside it. In the parent directory, run `python -m http.server 8000 --bind 127.0.0.1`.
3. Open the [local study desk](http://127.0.0.1:8000/code-trail/?lang=en). Opening the HTML file directly will prevent modules from loading. GitHub's automatic Source code archives contain distribution notes, verification files and the deployment workflow.

</details>

CodeTrail distributes the static application here. The development project is maintained privately. Browser-delivered code and lessons remain inspectable. The original licenses for v2.0.0 and v2.1.0 still apply. When reporting a problem, include the question ID, interface language, browser version and steps to reproduce it. Leave out personal data.

[Prerelease downloads](https://github.com/SiriZhao/code-trail/releases/tag/v2.2.0-rc.1) · [Issues](https://github.com/SiriZhao/code-trail/issues) · [Feedback guide](https://github.com/SiriZhao/code-trail/blob/main/CONTRIBUTING.md) · [MIT license](https://github.com/SiriZhao/code-trail/blob/main/LICENSE) · [Third-party notices](https://github.com/SiriZhao/code-trail/blob/main/THIRD_PARTY.txt) · [简体中文](https://github.com/SiriZhao/code-trail)
