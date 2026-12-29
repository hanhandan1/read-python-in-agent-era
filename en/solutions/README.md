[简体中文](../../solutions/README.md) · [Contents](../SUMMARY.md)

# Exercise solutions

[Return to exercises](../exercises/README.md)

## 001　Who reads the first line of code?

Which message appears first? Has the search happened?

```text
Question received
Searching sources
```

The first call now reports receipt. The second announces a search. Neither calls a search tool.　[Walkthrough](../book/001%20Who%20reads%20the%20first%20line%20of%20code.md)

## 002　Reading a call from its parentheses

Does a period start a new line?

```text
retrieve · 2 · items.awaiting confirmation
```

No. The period replaces the arrow and its spaces. The next message follows immediately.　[Walkthrough](../book/002%20Reading%20a%20call%20from%20its%20parentheses.md)

## 003　What happens to the old value when a name changes?

Which name changes in the last assignment?

```text
done queued
```

Only before moves to done. The original state still says queued.　[Walkthrough](../book/003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)

## 004　Why does typing 3 give us 33?

What becomes of the leading zero?

```text
0303
6
```

The strings retain both zeros in 0303. The integer has value 3 either way, so the sum stays 6.　[Walkthrough](../book/004%20Why%20does%20typing%203%20give%20us%2033.md)

## 005　Tracing a tool back to its import

What does rounding down omit?

```text
2
```

floor gives two full pages. The final three records get no page.　[Walkthrough](../book/005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

## 006　Where does a script start?

Does reversing the comparison silence the whole file?

```text
reading module
end of block
```

Only the middle message disappears on direct execution. An ordinary import would now start the task unexpectedly.　[Walkthrough](../book/006%20Where%20does%20a%20script%20start.md)

## 007　From source code to bytecode

Does a literal need a name lookup?

```text
('price',)
```

Only price remains in co_names. The literal 2 is a constant. No multiplication has run.　[Walkthrough](../book/007%20From%20source%20code%20to%20bytecode.md)

## 008　Where did the last batch go?

What if the total divides evenly?

```text
4.0 4 0
```

Twenty items fill four batches. Ordinary division still produces a float, but the remainder vanishes.　[Walkthrough](../book/008%20Where%20did%20the%20last%20batch%20go.md)

## 009　Why does the total cost look slightly off?

Does assigning 0.3 directly make it exact?

```text
0.3 30
True
```

It compares equal to the same literal because both round the same way. That does not make the underlying fraction exact.　[Walkthrough](../book/009%20Why%20does%20the%20total%20cost%20look%20slightly%20off.md)

## 010　How many lines are in the log?

How does a raw string change the length?

```text
question\nanswer
'question\\nanswer'
16
```

The slash and n survive as two characters, so the value grows by one and prints on one line.　[Walkthrough](../book/010%20How%20many%20lines%20are%20in%20the%20log.md)

## 011　Putting a variable in a progress message

What will .3f display?

```text
Done 2/3, progress 0.667 0.6666666666666666
```

Fixed-point formatting gives 0.667. The ratio printed beside the message still retains its original precision.　[Walkthrough](../book/011%20Putting%20a%20variable%20in%20a%20progress%20message.md)

## 012　Will a request at the limit pass?

Who loses access under a strict upper bound?

```text
allowed False
```

A request for exactly eight now fails. Smaller positive requests still pass.　[Walkthrough](../book/012%20Will%20a%20request%20at%20the%20limit%20pass.md)

## 013　How a default turns zero retries into three

Which expressions now reach the right operand?

```text
2 set False
```

Two survives or, enables the label through and and becomes False under not.　[Walkthrough](../book/013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

## 014　Telling None, zero and the empty string apart

When does the fallback finally apply?

```text
True 3
```

None makes missing true, so the retry count becomes three.　[Walkthrough](../book/014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)

## 015　Reading slices with two boundaries

What extra character slips into the date?

```text
Q 7
0528- 17
02
```

Index seven holds a hyphen. Moving the stop to eight includes it without affecting the other slices.　[Walkthrough](../book/015%20Reading%20slices%20with%20two%20boundaries.md)

## 016　Splitting and rejoining a configuration line

Will two adjacent commas be collapsed?

```text
['find', '', 'summarize', 'translate'] find /  / summarize / translate
```

They create an empty string. join still inserts a separator on either side of that empty field.　[Walkthrough](../book/016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

## 017　When does a list change in place?

Which task does pop without an index take?

```text
None verify ['find sources', 'write summary']
```

It takes the newly appended final task, leaving the original pair in place.　[Walkthrough](../book/017%20When%20does%20a%20list%20change%20in%20place.md)

## 018　Why does a one-item tuple need a comma?

What will index zero select now?

```text
index
5 i
```

The grouped expression is the string index. Its length is five and its first element is i.　[Walkthrough](../book/018%20Why%20does%20a%20one%20item%20tuple%20need%20a%20comma.md)

## 019　Missing fields in dictionaries

What changes when score is removed?

```text
API guide False 0
```

The membership test becomes False and get returns zero. With the key present, None was the stored value.　[Walkthrough](../book/019%20Missing%20fields%20in%20dictionaries.md)

## 020　Finding duplicates and gaps with sets

What does the reversed difference mean?

```text
['appendix'] ['index']
```

Only the appendix was visited outside the plan. The shared index remains in the intersection.　[Walkthrough](../book/020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)

## 021　Why did the backup change too?

Does replacing the entire list affect the backup?

```text
['find'] ['find']
```

The new binding belongs to active alone. Both backups still hold the original one-item content.　[Walkthrough](../book/021%20Why%20did%20the%20backup%20change%20too.md)

## 022　Which matching rule wins?

Which diagnosis survives with two independent tests?

```text
Shorten the text
```

The first test still detects blank input. The second measures the untrimmed length and overwrites the reason.　[Walkthrough](../book/022%20Which%20matching%20rule%20wins.md)

## 023　Tracking a growing list of results

How can we keep only first occurrences?

```text
['sources', 'example']
```

The extra membership check rejects the second copy after trimming. Earlier entries keep their order.　[Walkthrough](../book/023%20Tracking%20a%20growing%20list%20of%20results.md)

## 024　Page numbers start at one, indexes at zero

Does starting at ten skip nine pages?

```text
[0, 1, 2]
10 preface
11 contents
12 body
```

Only the labels change to ten through twelve. The original indices and page order stay fixed.　[Walkthrough](../book/024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)

## 025　Finding the exit from a while loop

Can the last success still be reached?

```text
2 False
```

The second failure exhausts a budget of two. The third result is never read.　[Walkthrough](../book/025%20Finding%20the%20exit%20from%20a%20while%20loop.md)

## 026　Skip one item or stop the search?

Which useful result is lost?

```text
['A']
```

Breaking at the blank prevents B from being read. Only A has reached the list.　[Walkthrough](../book/026%20Skip%20one%20item%20or%20stop%20the%20search.md)

## 027　How exceptions change control flow

Will a negative delay be rejected?

```text
read -5
```

The minus sign is valid integer syntax. Conversion succeeds and the success branch reports a negative value.　[Walkthrough](../book/027%20How%20exceptions%20change%20control%20flow.md)

## 028　Who releases resources when a read fails?

Is the stream also closed after a valid read?

```text
42
True
```

The success branch prints 42 before cleanup. closed is True in both runs.　[Walkthrough](../book/028%20Who%20releases%20resources%20when%20a%20read%20fails.md)

## 029　When does a function run?

Why does the same clean title cost two messages?

```text
start
cleaning
cleaning
Q&A guide
```

Each call runs the print even though trimming an already clean string leaves its value unchanged.　[Walkthrough](../book/029%20When%20does%20a%20function%20run.md)

## 030　Matching positional and keyword arguments

Does a six-character title still get a suffix at width six?

```text
Manual
Ma…
```

The inclusive test returns Manual unchanged. The other call still cuts at two characters.　[Walkthrough](../book/030%20Matching%20positional%20and%20keyword%20arguments.md)

## 031　How a default list remembers the previous user

What does an explicit empty list change?

```text
['question A'] ['question B'] False
```

The second call now appends to a distinct object. first retains only question A and the identity test fails.　[Walkthrough](../book/031%20How%20a%20default%20list%20remembers%20the%20previous%20user.md)

## 032　Checking every return path

What distinguishes an absent appendix from a match at zero?

```text
None False False
```

Both fail the truth test. Only the absent target returns None and fails the explicit presence check.　[Walkthrough](../book/032%20Checking%20every%20return%20path.md)

## 033　What does a name mean inside a function?

What if the assignment uses a different name?

```text
mode=concise concise
```

The expression still reads mode. Without a local binding it now finds the global concise value. The new option is unused.　[Walkthrough](../book/033%20What%20does%20a%20name%20mean%20inside%20a%20function.md)

## 034　How a closure remembers the last call

Does assigning b from a create another counter?

```text
1 2 3
```

It creates another reference to the same closure. Calls advance one sequence through three.　[Walkthrough](../book/034%20How%20a%20closure%20remembers%20the%20last%20call.md)

## 035　Following recursion through the call stack

How far does one extra leaf propagate?

```text
4
```

The deepest subtotal grows by one. Each caller adds its child's result, so the final count grows from three to four.　[Walkthrough](../book/035%20Following%20recursion%20through%20the%20call%20stack.md)

## 036　Expanding a list comprehension into a loop

Do the two versions still agree at eighteen?

```text
['Sam'] ['Ann', 'Sam'] False
```

Only the comprehension uses a strict comparison. It drops Ann while the expanded loop keeps her.　[Walkthrough](../book/036%20Expanding%20a%20list%20comprehension%20into%20a%20loop.md)

## 037　Which records disappear in a dictionary?

Does a lower version lose to the larger one?

```text
3 2 0
```

The final zero overwrites one. Choosing the newest version would require an explicit comparison.　[Walkthrough](../book/037%20Which%20records%20disappear%20in%20a%20dictionary.md)

## 038　Capturing the middle items with a star

Can a trace have no intermediate steps?

```text
question [] answer
['question', 'answer']
```

With two endpoints, steps becomes an empty list. Spreading it adds nothing to the report.　[Walkthrough](../book/038%20Capturing%20the%20middle%20items%20with%20a%20star.md)

## 039　Reading * and ** in tool calls

What shape does args have without the first star?

```text
find (['function', 'argument'],)
{'limit': 2} 2
```

The entire list occupies one position in a one-element tuple. Keyword options still arrive separately.　[Walkthrough](../book/039%20Reading%20and%20in%20tool%20calls.md)

## 040　The key function behind a sort

Does ascending order reverse the tie?

```text
[('A', 8), ('C', 8), ('B', 9)]
[('A', 8), ('B', 9), ('C', 8)]
```

A still precedes C. Both now come before B. The original input list never moves.　[Walkthrough](../book/040%20The%20key%20function%20behind%20a%20sort.md)

## 041　What does the walrus operator save?

What happens if trimming comes before the test?

```text
'A'
```

The blank line becomes empty, ending the loop before B. Trim after testing for end of stream.　[Walkthrough](../book/041%20What%20does%20the%20walrus%20operator%20save.md)

## 042　Matching the shape of a message

Where does a zero count go?

```text
no hits
```

The first guard fails even though the shape matches. The literal zero in the second case accepts it.　[Walkthrough](../book/042%20Matching%20the%20shape%20of%20a%20message.md)

## 043　Why create two instances of the same class?

What if both names refer to one task?

```text
Hill Hill
```

Assigning b from a skips construction. Both lookups then see Hill.　[Walkthrough](../book/043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)

## 044　Who supplies self in a method call?

Which meter receives the final two units?

```text
3
```

A temporary instance receives them. The saved meter still holds three.　[Walkthrough](../book/044%20Who%20supplies%20self%20in%20a%20method%20call.md)

## 045　Why do two sessions share a history?

Does assignment through a affect b?

```text
[]
```

Assignment creates an instance attribute on a. The class list visible through b stays empty.　[Walkthrough](../book/045%20Why%20do%20two%20sessions%20share%20a%20history.md)

## 046　Finding the next implementation with super()

Which spaces survive if cleanup is bypassed?

```text
'source=  index  '
```

Both leading and trailing spaces remain inside the tagged result. repr makes them visible.　[Walkthrough](../book/046%20Finding%20the%20next%20implementation%20with%20super.md)

## 047　One call, different objects and behaviors

Which field disappears in compact mode?

```text
preface
```

The compact renderer reads just the title, so the page remains in the record but disappears from the result.　[Walkthrough](../book/047%20One%20call%20different%20objects%20and%20behaviors.md)

## 048　Composition with a retriever and an assistant

Who supplies the missing-topic message?

```text
found: unlisted
```

The index supplies its fallback. The assistant still adds its usual prefix.　[Walkthrough](../book/048%20Composition%20with%20a%20retriever%20and%20an%20assistant.md)

## 049　What can an abstract class enforce?

Will a method called search satisfy run?

```text
missing implementation
```

No. The inherited run remains abstract. The conditional reports the missing implementation without constructing Search.　[Walkthrough](../book/049%20What%20can%20an%20abstract%20class%20enforce.md)

## 050　How for uses iter() and next()

Does copying the collection exhaust the cursor?

```text
query
['query', 'summarize']
summarize
```

No. list uses the original collection independently. The cursor still yields summarize.　[Walkthrough](../book/050%20How%20for%20uses%20iter%20and%20next.md)

## 051　Where does execution resume after yield?

Why do both internal messages precede the list?

```text
ready
open
resume
['top', 'bottom']
```

list exhausts the generator before the outer print runs. The two yielded values are displayed together.　[Walkthrough](../book/051%20Where%20does%20execution%20resume%20after%20yield.md)

## 052　Does a lazy pipeline remember an old condition?

What does an eager list capture?

```text
[5, 9]
```

The list tests against four immediately, retaining five and nine. Later reassignment cannot remove either item.　[Walkthrough](../book/052%20Does%20a%20lazy%20pipeline%20remember%20an%20old%20condition.md)

## 053　Where does a decorated name point?

What if the wrapper forgets return?

```text
calling search
None
```

The search still runs and the log appears, but the wrapper falls through and returns None.　[Walkthrough](../book/053%20Where%20does%20a%20decorated%20name%20point.md)

## 054　How a decorator with arguments is built

Will counting encoded bytes give the same answer?

```text
5
```

The two symbols occupy two and three UTF-8 bytes respectively. The byte count is five while the character count is two.　[Walkthrough](../book/054%20How%20a%20decorator%20with%20arguments%20is%20built.md)

## 055　What happens when a with block ends?

What changes if read prints instead of returning?

```text
open
sources
close
None
```

The data appears inside the block before close. The outer print then receives None.　[Walkthrough](../book/055%20What%20happens%20when%20a%20with%20block%20ends.md)

## 056　The special methods behind len() and if

Does an empty batch pass an identity check?

```text
0
run
```

It is a real Batch object distinct from None, so the revised branch runs.　[Walkthrough](../book/056%20The%20special%20methods%20behind%20len%20and%20if.md)

## 057　What do type annotations guarantee?

What changes when the quotes disappear?

```text
24 int
```

Integer multiplication produces 24 of type int. The function itself is unchanged.　[Walkthrough](../book/057%20What%20do%20type%20annotations%20guarantee.md)

## 058　Optional arguments and nullable values

What else does a broad falsy check replace?

```text
30 30 5
```

It also substitutes thirty for an explicit zero. Five still passes unchanged.　[Walkthrough](../book/058%20Optional%20arguments%20and%20nullable%20values.md)

## 059　Describing a dictionary with TypedDict

Will an empty source trigger the fallback?

```text
Sea 
```

The key exists, so get returns its empty value. Only the title and separator remain visible.　[Walkthrough](../book/059%20Describing%20a%20dictionary%20with%20TypedDict.md)

## 060　Linking input and output with a type variable

Can a type-correct implementation return the wrong item?

```text
9 body
```

Yes. Index minus one selects the last element. The number becomes nine after addition and the label becomes body.　[Walkthrough](../book/060%20Linking%20input%20and%20output%20with%20a%20type%20variable.md)

## 061　Expressing caller requirements with Protocol

How much padding was removed?

```text
9
```

Two spaces on each side contribute four extra characters when strip is omitted.　[Walkthrough](../book/061%20Expressing%20caller%20requirements%20with%20Protocol.md)

## 062　Where do dataclass methods come from?

Can the caller still create sharing?

```text
Plan(name='A', steps=['retrieve']) Plan(name='B', steps=['retrieve'])
```

Explicitly passing the first list bypasses the second factory. Appending through a then changes both displays.　[Walkthrough](../book/062%20Where%20do%20dataclass%20methods%20come%20from.md)

## 063　Validating an unknown page count

What slips through an isinstance check?

```text
[True, None, 3, None]
```

True is an instance of int and compares like one. The function returns the original Boolean, while text and eleven still fail.　[Walkthrough](../book/063%20Validating%20an%20unknown%20page%20count.md)

## 064　Which name does import introduce?

Will the two median calls differ?

```text
2 2
```

Both resolve to the same function with the same input and return two.　[Walkthrough](../book/064%20Which%20name%20does%20import%20introduce.md)

## 065　Following a package path to a submodule

What does the submodule call itself?

```text
urllib.parse
urllib.parse
True
```

Its full name is urllib.parse, matching the function's module here. The identity check remains true.　[Walkthrough](../book/065%20Following%20a%20package%20path%20to%20a%20submodule.md)

## 066　What does the main guard prevent?

Why does the task run twice now?

```text
prepare __main__
run task
prepare __main__
run task
```

Both simulated loads supply the entry marker, so each enters the branch.　[Walkthrough](../book/066%20What%20does%20the%20main%20guard%20prevent.md)

## 067　Why does the project fail on another machine?

Which tested interpreter loses support?

```text
(3, 9) False
(3, 10) False
(3, 13) True
```

The new floor excludes 3.10 in addition to 3.9. The 3.13 pair still passes.　[Walkthrough](../book/067%20Why%20does%20the%20project%20fail%20on%20another%20machine.md)

## 068　Why is the string "false" truthy?

Does changing the text affect both tests?

```text
True True
```

The raw string stays nonempty in both runs. Only the parsed flag changes to True.　[Walkthrough](../book/068%20Why%20is%20the%20string%20false%20truthy.md)

## 069　Which configuration takes precedence?

What changes if local settings come last?

```text
15 {'level': 'DEBUG'}
```

The timeout becomes fifteen. The local log mapping still contains just the level.　[Walkthrough](../book/069%20Which%20configuration%20takes%20precedence.md)

## 070　Why a second import reuses the module

Which identity test changes with a different second import?

```text
False
True
```

The two aliases refer to different modules. The first still matches the cached JSON module.　[Walkthrough](../book/070%20Why%20a%20second%20import%20reuses%20the%20module.md)

## 071　Reading path components with pathlib

Why does the intermediate empty suffix matter?

```text
notes report.tar.gz
report.tar ['.tar', '.gz']
notes/report.md
```

It removes .gz first, leaving .tar for the next replacement. The final name becomes report.md.　[Walkthrough](../book/071%20Reading%20path%20components%20with%20pathlib.md)

## 072　Where does the next read() begin?

Which character moves into the second read?

```text
7
π
€AI
```

Reading one character consumes only pi. The euro sign and AI remain together.　[Walkthrough](../book/072%20Where%20does%20the%20next%20read%20begin.md)

## 073　What do the quotes in JSON contain?

Why do quotes and slashes appear?

```text
"{\"title\": \"index\", \"done\": false, \"page\": null}"
str {"title": "index", "done": false, "page": null}
```

The outer encoder escapes the inner quotes. One loads call leaves JSON text instead of a dictionary.　[Walkthrough](../book/073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)

## 074　Extracting an ID from a log with a regex

Why does the prefix reappear?

```text
['id=007', 'id=8']
```

Removing the group changes what findall returns, even though the same two spans match.　[Walkthrough](../book/074%20Extracting%20an%20ID%20from%20a%20log%20with%20a%20regex.md)

## 075　Why is the log message missing?

Will DEBUG on the handler reveal the start message?

```text
INFO start
WARNING missing page number
```

Yes. The INFO logger permits it and the handler now does too. A DEBUG message would still fail upstream.　[Walkthrough](../book/075%20Why%20is%20the%20log%20message%20missing.md)

## 076　One instant, two calendar dates

Does relabeling move the date forward?

```text
2026-01-01T18:00:00+08:00
False
```

No. The clock still says eighteen but now at UTC plus eight, so equality fails.　[Walkthrough](../book/076%20One%20instant%20two%20calendar%20dates.md)

## 077　The most frequent tool and the first tool

Does get apply the same missing-count rule?

```text
[('search', 2), ('summarize', 2)]
None
```

The inherited dictionary method returns None without an explicit fallback. The ranking is unchanged.　[Walkthrough](../book/077%20The%20most%20frequent%20tool%20and%20the%20first%20tool.md)

## 078　What happens to & in a search query?

What is lost in the hand-built query?

```text
https://example.invalid/books?q=A&B&page=2
{'q': ['A'], 'page': ['2']}
```

The raw ampersand starts another field. The parsed search term becomes A and the bare B is ignored here.　[Walkthrough](../book/078%20What%20happens%20to%20in%20a%20search%20query.md)

## 079　When is an HTTP request actually sent?

Why do both lengths become nineteen?

```text
POST /notes
19 19
```

The ASCII escape for the euro sign occupies six characters. All characters now encode as one byte each.　[Walkthrough](../book/079%20When%20is%20an%20HTTP%20request%20actually%20sent.md)

## 080　Is HTTP 200 enough to trust an answer?

Does quoting seven change the status?

```text
7
no body
```

The status stays 200. The field now meets the string contract and passes. The empty response still skips decoding.　[Walkthrough](../book/080%20Is%20HTTP%20200%20enough%20to%20trust%20an%20answer.md)

## 081　Does an empty page end the search?

Can the final record still be reached?

```text
['A']
```

The second page now returns None as its successor. The loop ends before C can supply B.　[Walkthrough](../book/081%20Does%20an%20empty%20page%20end%20the%20search.md)

## 082　Mapping a route to a handler

Why does the second status change?

```text
(200, ['preface'])
(404, 'path not found')
```

No route owns the new path. The dispatcher falls through to 404 instead of recognizing a method mismatch.　[Walkthrough](../book/082%20Mapping%20a%20route%20to%20a%20handler.md)

## 083　Who fills in SQL placeholders?

Does a different title require different SQL?

```text
[(2,)]
```

Only the bound value changes. The second title selects the row with ID two.　[Walkthrough](../book/083%20Who%20fills%20in%20SQL%20placeholders.md)

## 084　Using two reads to see transaction boundaries

What happens if the update is committed?

```text
done
done
```

Both reads show done. The second read now sees the committed change.　[Walkthrough](../book/084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md)

## 085　Who is waiting for whom?

How much does a third shorter wait add?

```text
10 5
```

Serial time rises to ten. Perfect overlap still takes five because the longest wait is unchanged.　[Walkthrough](../book/085%20Who%20is%20waiting%20for%20whom.md)

## 086　Collecting results from a thread pool

Which titles keep trailing spaces?

```text
['contents', 'preface ', 'index ']
```

Left stripping leaves the space after preface and index. The positions remain stable.　[Walkthrough](../book/086%20Collecting%20results%20from%20a%20thread%20pool.md)

## 087　Process boundaries and the GIL

What if the worker uses a shallow copy?

```text
['A', 'B'] ['A', 'B']
```

Both dictionaries now reference the same list. Appending B appears in the parent too.　[Walkthrough](../book/087%20Process%20boundaries%20and%20the%20GIL.md)

## 088　When does a coroutine start running?

Does changing the return value alter message order?

```text
object created
enter function
body
```

Object creation still precedes entry. Only the final returned text changes to body.　[Walkthrough](../book/088%20When%20does%20a%20coroutine%20start%20running.md)

## 089　Waiting for tasks with gather()

What does swapping the two calls change?

```text
['Chapter 1', 'Chapter 3']
```

The result list now starts with chapter one. The output alone still cannot establish timing.　[Walkthrough](../book/089%20Waiting%20for%20tasks%20with%20gather.md)

## 090　Who takes a task from the queue?

Which item leaves first with two submissions?

```text
2 1
```

Page two arrives first and one item remains. Capacity is still three.　[Walkthrough](../book/090%20Who%20takes%20a%20task%20from%20the%20queue.md)

## 091　How an update gets lost

Does a fresh read solve every race?

```text
2
```

It gives two for this deliberately ordered trace. Another interleaving could still interfere without synchronization.　[Walkthrough](../book/091%20How%20an%20update%20gets%20lost.md)

## 092　How many tokens are in a sentence?

Can the text stay identical while the IDs change?

```text
ReadCode 8 3 [2, 3, 9]
```

Re and ad join back into Read. ReadCode still has eight characters but now needs three IDs.　[Walkthrough](../book/092%20How%20many%20tokens%20are%20in%20a%20sentence.md)

## 093　Dividing up the context window

Why are five units left unused?

```text
['follow-up'] 5
```

The six-unit example no longer fits after the follow-up. break prevents checking the five-unit request behind it.　[Walkthrough](../book/093%20Dividing%20up%20the%20context%20window.md)

## 094　Inspecting the prompt before sending it

Will changing the task rewrite the source?

```text
{"task": "turn this into a reminder", "material": "Submit by Friday", "format": "one sentence"}
```

Only the task field changes. The Friday deadline and format stay fixed. No model is called.　[Walkthrough](../book/094%20Inspecting%20the%20prompt%20before%20sending%20it.md)

## 095　How attention combines clues

Which value now dominates?

```text
[1.0, 9.0] 10.0
```

The larger value receives three quarters of the weight. Its contribution rises to nine and the total becomes ten.　[Walkthrough](../book/095%20How%20attention%20combines%20clues.md)

## 096　From candidate scores to the next token

Can the runner-up gain probability without overtaking the leader?

```text
[0.731, 0.269]
```

Doubling the temperature reduces the effective gap. The second share rises from about 0.119 to 0.269.　[Walkthrough](../book/096%20From%20candidate%20scores%20to%20the%20next%20token.md)

## 097　How embedding directions capture similarity

Why does a longer vector score one?

```text
1.0
```

The new vector points exactly along the query. The numerator and denominator are both seven.　[Walkthrough](../book/097%20How%20embedding%20directions%20capture%20similarity.md)

## 098　Checking structured output

Where is JSON true stopped?

```text
review
```

It decodes to a Python Boolean. The exact integer test fails before the range comparison.　[Walkthrough](../book/098%20Checking%20structured%20output.md)

## 099　Who chooses the agent’s next step?

What if the topic is unknown?

```text
unlisted
```

The lookup stores the fallback as an observation. The next turn reports it without inventing a page.　[Walkthrough](../book/099%20Who%20chooses%20the%20agent%20s%20next%20step.md)

## 100　Where does a model call begin and end?

Why does the answer change without editing ask?

```text
editors
```

The new query selects the editors entry. The same cleanup removes its padding.　[Walkthrough](../book/100%20Where%20does%20a%20model%20call%20begin%20and%20end.md)

## 101　Required fields in a tool description

What makes page compulsory?

```text
missing fields ['page']
```

Adding page to required exposes its absence. Describing its type alone never required it.　[Walkthrough](../book/101%20Required%20fields%20in%20a%20tool%20description.md)

## 102　Resolving a tool name to a function

Can a proposed publish action create a new tool?

```text
request denied
```

No callable is registered under that name. The refusal branch runs without executing a tool.　[Walkthrough](../book/102%20Resolving%20a%20tool%20name%20to%20a%20function.md)

## 103　Why a tool result needs a call ID

Does the year slide into the absent author's place?

```text
author pending
year 2025
```

The missing ID gets pending. The year stays associated with b.　[Walkthrough](../book/103%20Why%20a%20tool%20result%20needs%20a%20call%20ID.md)

## 104　Tracing MCP messages to a tool

Does selecting page fifteen change the routing?

```text
{"jsonrpc": "2.0", "id": 17, "method": "tools/call", "params": {"name": "lookup", "arguments": {"page": 15}}}
```

Only the nested argument changes. The tool name, method and illustrative request ID stay the same across separate runs.　[Walkthrough](../book/104%20Tracing%20MCP%20messages%20to%20a%20tool.md)

## 105　Memory, planning and stopping conditions

What changes at a two-action limit?

```text
done []
```

Both outstanding steps run. The remaining list becomes empty and the report says done.　[Walkthrough](../book/105%20Memory%20planning%20and%20stopping%20conditions.md)

## 106　Chunking evidence for RAG

Which pair disappears without overlap?

```text
0 Use the east entrance. Open as usual on weekends
2 self-service returns. staff service unavailable
```

The middle window combining weekend opening and self-service returns is lost. Each sentence still occurs somewhere.　[Walkthrough](../book/106%20Chunking%20evidence%20for%20RAG.md)

## 107　Why ranking can miss the answer

Why does A enter without any score changing?

```text
[('B', 2), ('A', 1)]
```

The cutoff now admits the runner-up with one matching term. B still leads with two.　[Walkthrough](../book/107%20Why%20ranking%20can%20miss%20the%20answer.md)

## 108　Tracing a citation to the original sentence

What happens to the staffing claim?

```text
review needed
```

The source exists but the proposed sentence does not. The result requires review.　[Walkthrough](../book/108%20Tracing%20a%20citation%20to%20the%20original%20sentence.md)

## 109　How a state machine prevents skipped steps

Why does adding approval unlock publication?

```text
current published
```

PASS moves the draft from review to approved. The publish transition exists from that state.　[Walkthrough](../book/109%20How%20a%20state%20machine%20prevents%20skipped%20steps.md)

## 110　What agents pass to one another

Which change forces the draft back?

```text
send back
```

The authoritative record now says closed. The proposal still says open, so equality fails.　[Walkthrough](../book/110%20What%20agents%20pass%20to%20one%20another.md)

## 111　Retries, budgets and duplicate charges

What does one additional unit buy?

```text
timeout 3
success 0
```

Six funds two attempts. After the timeout three remain, exactly enough for the success.　[Walkthrough](../book/111%20Retries%20budgets%20and%20duplicate%20charges.md)

## 112　Evaluating changes with a fixed set of questions

Which question benefits from a deeper cutoff?

```text
[True, True, False] 2/3
```

B becomes visible at rank two. C already passed and E is still missing, so hits rise from one to two out of three.　[Walkthrough](../book/112%20Evaluating%20changes%20with%20a%20fixed%20set%20of%20questions.md)

## 113　Following calls from entry point to data source

Which messages change after correcting the page?

```text
enter main
enter service
enter index
iterator on page 26
```

The entry sequence stays fixed. Only the final formatted reference changes to page twenty-six.　[Walkthrough](../book/113%20Following%20calls%20from%20entry%20point%20to%20data%20source.md)

## 114　Why did the same function take a different branch?

What if the command line supplies no mode?

```text
defaults brief
profile detailed
CLI detailed
3
```

The profile's detailed choice remains. The limit still comes from the defaults.　[Walkthrough](../book/114%20Why%20did%20the%20same%20function%20take%20a%20different%20branch.md)

## 115　Finding the error in a traceback

Why does the traceback disappear for digits?

```text
10
```

Conversion succeeds. The caller prints ten and the exception handler never runs.　[Walkthrough](../book/115%20Finding%20the%20error%20in%20a%20traceback.md)

## 116　Spotting behavior changes in a Git diff

Which new case distinguishes a larger inclusive limit?

```text
--- old.py
+++ new.py
@@ -1,2 +1,2 @@
 def allow(n):
-    return n <= 3
+    return n <= 4
```

Four becomes valid under the second patch. Three remains valid relative to the original inclusive rule.　[Walkthrough](../book/116%20Spotting%20behavior%20changes%20in%20a%20Git%20diff.md)

## 117　Turning a bug into a regression test

Which failure vanishes after restoring equality?

```text
FAIL []
```

Attempt three now returns True. Two and four still behave as required. The empty failure list covers only these cases.　[Walkthrough](../book/117%20Turning%20a%20bug%20into%20a%20regression%20test.md)

## 118　Finding repeated work with cache statistics

Why does the final AI still print after eviction?

```text
AI
DB
AI
hits 0 misses 3
```

With one slot, db displaces ai. The last ai is recomputed. Outputs agree but misses rise to three.　[Walkthrough](../book/118%20Finding%20repeated%20work%20with%20cache%20statistics.md)

## 119　Following tool permissions to side effects

When does the effect list change?

```text
executed [('preview', 'draft A')]
```

Only the exact approved pair passes. The revised proposal targets draft A and records one effect.　[Walkthrough](../book/119%20Following%20tool%20permissions%20to%20side%20effects.md)

## 120　Library assistant 1 · Acceptance criteria

Why can a corrected expectation reveal a second defect?

```text
fix needed public roster
fix needed public replacement
checked 3
```

Replacement now requires R3. The draft lacks that entry, so the new failure joins the existing access failure.　[Walkthrough](../book/120%20Library%20assistant%201%20Acceptance%20criteria.md)

## 121　Library assistant 2 · Filtering by access rights

Why is R2 now searchable?

```text
['R1', 'R2', 'R3']
```

The allowed set explicitly includes internal material. Such an expansion needs a corresponding change in reader authority.　[Walkthrough](../book/121%20Library%20assistant%202%20Filtering%20by%20access%20rights.md)

## 122　Library assistant 3 · Matching everyday language to rules

Will a seat reservation question match every rule?

```text
[] []
```

It contributes no recognized terms. The explicit nonempty guard prevents any match.　[Walkthrough](../book/122%20Library%20assistant%203%20Matching%20everyday%20language%20to%20rules.md)

## 123　Library assistant 4 · Stopping on conflicting evidence

Why does a borrowing restriction remove the conflict here?

```text
cite R1
```

The second record no longer contains return. Only R1 matches both terms, so the single-hit branch can cite it.　[Walkthrough](../book/123%20Library%20assistant%204%20Stopping%20on%20conflicting%20evidence.md)

## 124　Library assistant 5 · Calling a restricted search tool

Can an edit request reuse an allowed term?

```text
unsupported
```

The registry contains no edit function. The first condition rejects it before any search runs.　[Walkthrough](../book/124%20Library%20assistant%205%20Calling%20a%20restricted%20search%20tool.md)

## 125　Library assistant 6 · Citing the exact sentence

What should happen to an obsolete R9 reference?

```text
source expired
```

The list has exactly one ID but lookup finds no current text. The expired-source branch prevents a fabricated quote.　[Walkthrough](../book/125%20Library%20assistant%206%20Citing%20the%20exact%20sentence.md)

## 126　Library assistant 7 · Rerunning tests after a merge

Why do two checks fail after adding weekend to R3?

```text
Sunday return [R1]weekend self-service returns PASS
roster no evidence PASS
replacement [R3]weekend replacement at front desk FAIL
weekend replacement [R3]weekend replacement at front desk FAIL
```

The replacement quote now differs from its expected wording. The combined question also gains a match where none was expected. The roster remains hidden.　[Walkthrough](../book/126%20Library%20assistant%207%20Rerunning%20tests%20after%20a%20merge.md)

## 127　Bytes in memory and files on disk

Will B survive if we keep only three bytes?

```text
3 Aπ 2
```

A occupies one byte and pi occupies two. The first three bytes form two whole characters and leave B out.　[Walkthrough](../book/127%20Bytes%20in%20memory%20and%20files%20on%20disk.md)

## 128　Linux paths and working directories

Where does the relative path point after entering tests?

```text
/repo/tests/notes/index.txt
```

The target now includes tests. For a module-relative file explicitly choose the module directory as the base.　[Walkthrough](../book/128%20Linux%20paths%20and%20working%20directories.md)

## 129　Linux pipes and exit codes

Does exit code 2 erase the text?

```text
ready False
```

The write came first and the buffer flushes on ordinary shutdown. The parent sees ready but accepts only zero for indexing.　[Walkthrough](../book/129%20Linux%20pipes%20and%20exit%20codes.md)

## 130　From a script to a command-line question

Who supplies a question when none is given?

```text
main.py
```

The question mark accepts zero or one value. An empty list selects entry and the mapping supplies main.py.　[Walkthrough](../book/130%20From%20a%20script%20to%20a%20command%20line%20question.md)

## 131　A queue for shortest dependency paths

Can we still reach the database without the shortcut?

```text
2
```

The index still leads to the database in two hops instead of one. The back edge cannot enqueue the entry again.　[Walkthrough](../book/131%20A%20queue%20for%20shortest%20dependency%20paths.md)

## 132　Closure cells in bytecode

Will the literal still require a closure cell?

```text
4 () False
```

The function no longer references limit. Its free-variable tuple is empty even though the result is unchanged.　[Walkthrough](../book/132%20Closure%20cells%20in%20bytecode.md)

## 133　Binding tool arguments with inspect

Will an unknown key silently select the default?

```text
invalid
```

An unexpected keyword raises TypeError. Omitting line without extra keys lets apply_defaults supply one.　[Walkthrough](../book/133%20Binding%20tool%20arguments%20with%20inspect.md)

## 134　Environments and dependency constraints

Which candidate survives an exclusive upper bound of 2.2?

```text
(2, 0)
```

The bound rejects 2.2 and the exclusion removes 2.1. Only 2.0 remains. Real prereleases need a packaging-aware parser.　[Walkthrough](../book/134%20Environments%20and%20dependency%20constraints.md)

## 135　Adapters and dependency injection

Who unwraps a nested reply?

```text
B
```

The second adapter reads message and then text. The caller still just trims whitespace.　[Walkthrough](../book/135%20Adapters%20and%20dependency%20injection.md)

## 136　Streaming APIs and message boundaries

Will the second event be committed without its newline?

```text
1
True
```

The framing rule requires a newline. The tail stays buffered. At connection close report truncation instead of discarding it.　[Walkthrough](../book/136%20Streaming%20APIs%20and%20message%20boundaries.md)

## 137　Unique constraints and duplicate writes

Does a new ID overwrite the first row?

```text
2
```

The new key inserts a second row. Reusing the original key leaves the first result intact.　[Walkthrough](../book/137%20Unique%20constraints%20and%20duplicate%20writes.md)

## 138　Vector shapes and embedding lookup

Which coordinate stays fixed when the first token repeats?

```text
[2.0, 1.0, 1.0]
```

Both rows end in one. Repetition shifts only the first two averages.　[Walkthrough](../book/138%20Vector%20shapes%20and%20embedding%20lookup.md)

## 139　Local inference and output projection

Does swapping hidden components change the vocabulary?

```text
{'read': 2, 'stop': 2} read
```

The vocabulary stays fixed. Scores move from four and one to two and two. On a tie max selects the first entry.　[Walkthrough](../book/139%20Local%20inference%20and%20output%20projection.md)

## 140　Model SDK response adapters

Is receiving an object enough when there is no text?

```text
needs_action
```

An empty collection yields needs_action. The host should inspect the stop reason to distinguish a tool request from truncation or refusal.　[Walkthrough](../book/140%20Model%20SDK%20response%20adapters.md)

## 141　Writing an agent observation loop

Why is one turn insufficient even when the lookup succeeds?

```text
incomplete
```

Turn one only records an observation. Without another turn to answer, the loop exhausts and runs else.　[Walkthrough](../book/141%20Writing%20an%20agent%20observation%20loop.md)

## 142　Choosing prompt context

Which evidence drops out if we reserve one more output token?

```text
['scope', 'error'] 2
```

The allowance falls from eight to seven. The error costs five and the example needs three. Mandatory scope remains.　[Walkthrough](../book/142%20Choosing%20prompt%20context.md)

## 143　Memory isolation and expiry

Is a memory valid at the exact expiry time?

```text
None
```

The upper bound is exclusive. Expired data stays in storage but is no longer returned. Physical cleanup is separate.　[Walkthrough](../book/143%20Memory%20isolation%20and%20expiry.md)

## 144　MCP client and server roles

If the reply ID changes, did the tool run?

```text
mismatch
```

The server already computed the text. Rejecting a mismatched reply cannot undo a server action.　[Walkthrough](../book/144%20MCP%20client%20and%20server%20roles.md)

## 145　Skill manifests and capabilities

Can a read-only version start?

```text
ready
```

All requirements are covered. The empty difference permits startup. Each call still needs argument and path checks.　[Walkthrough](../book/145%20Skill%20manifests%20and%20capabilities.md)

## 146　Vector retrieval with an evidence threshold

Does a higher cutoff change the winner?

```text
tests None
```

Tests still wins at 0.8. The higher cutoff changes only whether its evidence reaches generation.　[Walkthrough](../book/146%20Vector%20retrieval%20with%20an%20evidence%20threshold.md)

## 147　Versioned handoffs between agents

Which condition changes when the review catches up?

```text
merge
```

The second revision now matches the active draft. Both approval flags were already true.　[Walkthrough](../book/147%20Versioned%20handoffs%20between%20agents.md)

## 148　Reading framework scheduling through state graphs

Does replacement preserve history?

```text
['test']
```

The node emits only a delta. Replacement loses read. Inspect the reducer selected for that field.　[Walkthrough](../book/148%20Reading%20framework%20scheduling%20through%20state%20graphs.md)

## 149　Previewing browser and file actions

Why stop after removing the region filter?

```text
stop
```

Both buttons match. A real download also needs a controlled directory, filename and collision check.　[Walkthrough](../book/149%20Previewing%20browser%20and%20file%20actions.md)

## 150　Locating edits with the AST

Which extra candidate appears under recursive traversal?

```text
[('run', 1), ('check', 2)]
```

The nested check becomes visible. Editing by short name alone could target the wrong scope.　[Walkthrough](../book/150%20Locating%20edits%20with%20the%20AST.md)

## 151　Binding approval to a specific edit

Why does a second attempt fail even when the first passes?

```text
0 True 0
1 False 0
```

The first accepted attempt consumes the grant. A matching revision alone cannot authorize the second.　[Walkthrough](../book/151%20Binding%20approval%20to%20a%20specific%20edit.md)

## 152　Checkpoints and failure recovery

Will step two run again with a stored receipt?

```text
['report']
```

The checkpoint still points at step two but the receipt skips it. This replay uses known local state.　[Walkthrough](../book/152%20Checkpoints%20and%20failure%20recovery.md)

## 153　Evaluation sets and false approvals

Do equal scores imply the same failure mode?

```text
2 3 []
```

The original admits a forbidden second case. The variant denies a valid first case. Accuracy hides the distinction.　[Walkthrough](../book/153%20Evaluation%20sets%20and%20false%20approvals.md)

## 154　Ordering web and desktop events

What appears if older IDs may update the view?

```text
old
```

The second result appears first and is overwritten by the late first response.　[Walkthrough](../book/154%20Ordering%20web%20and%20desktop%20events.md)

## 155　Deployment and tail latency

Why does one more slow request cause a jump?

```text
900 900
```

Rank nineteen of twenty is ten with one slow sample and nine hundred with two. The threshold crosses a discrete rank.　[Walkthrough](../book/155%20Deployment%20and%20tail%20latency.md)

## 156　Following entry points in an open-source package

Does changing the right side require a different module?

```text
reader.cli review
```

The module remains reader.cli. The wrapper now resolves review. Verify that it exists and accepts a no-argument call.　[Walkthrough](../book/156%20Following%20entry%20points%20in%20an%20open%20source%20package.md)

## 157　Reviewing an AI-generated change

Why block a change even if tests pass?

```text
False ['test_rule.py']
```

The protected tests also changed. Confirm an explicit reason to modify acceptance criteria before merging.　[Walkthrough](../book/157%20Reviewing%20an%20AI%20generated%20change.md)

## 158　Closing the repair loop

Which faulty patch slips through if the outside case is removed?

```text
0 True
```

Allowing four passes both remaining checks and ends the search early. The outside counterexample rules it out.　[Walkthrough](../book/158%20Closing%20the%20repair%20loop.md)
