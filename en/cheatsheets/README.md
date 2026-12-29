[简体中文](../../cheatsheets/README.md) · [Contents](../SUMMARY.md)

# Quick reference

Check the receiver type when different objects use the same method name.

`print`　Write arguments to the output stream with a separator and terminator. The return value is None. [↗ 001](../book/001%20Who%20reads%20the%20first%20line%20of%20code.md)

`()`　Call a callable, group expressions or enclose a tuple. [↗ 001](../book/001%20Who%20reads%20the%20first%20line%20of%20code.md)

`quotes`　Delimit string data. The surrounding quotes usually stay out of the value. [↗ 001](../book/001%20Who%20reads%20the%20first%20line%20of%20code.md)

`numbers`　Unquoted numeric literals support arithmetic. [↗ 001](../book/001%20Who%20reads%20the%20first%20line%20of%20code.md)

`,`　Separate arguments or elements. A trailing comma creates a one-element tuple. [↗ 002](../book/002%20Reading%20a%20call%20from%20its%20parentheses.md)

`sep`　Text inserted between print arguments. [↗ 002](../book/002%20Reading%20a%20call%20from%20its%20parentheses.md)

`end`　Text appended after the last print argument. [↗ 002](../book/002%20Reading%20a%20call%20from%20its%20parentheses.md)

`=`　Evaluate the right side and bind or assign the result. [↗ 003](../book/003%20What%20happens%20to%20the%20old%20value%20when%20a%20name%20changes.md)

`str`　Unicode text. Calling str produces a readable representation. [↗ 004](../book/004%20Why%20does%20typing%203%20give%20us%2033.md)

`int`　An integer. Parse decimal text with int or truncate a float toward zero. [↗ 004](../book/004%20Why%20does%20typing%203%20give%20us%2033.md)

`float`　A floating-point number with finite precision. [↗ 004](../book/004%20Why%20does%20typing%203%20give%20us%2033.md)

`type`　With one argument, return its runtime class. [↗ 004](../book/004%20Why%20does%20typing%203%20give%20us%2033.md)

`input`　Read a line of text without its final newline. [↗ 004](../book/004%20Why%20does%20typing%203%20give%20us%2033.md)

`import`　Load a module and bind a name. [↗ 005](../book/005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

`from`　Select a name from a module in an import statement. [↗ 005](../book/005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

`as`　Introduce a local alias or bind a context result or exception. [↗ 005](../book/005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

`.`　Look up an attribute on the object to the left. [↗ 005](../book/005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

`ceil`　Round up to the smallest integer at least as large. [↗ 005](../book/005%20Tracing%20a%20tool%20back%20to%20its%20import.md)

`__name__`　The module name or a callable's declared name. Direct script execution uses __main__. [↗ 006](../book/006%20Where%20does%20a%20script%20start.md)

`indentation`　Leading whitespace groups statements into suites. [↗ 006](../book/006%20Where%20does%20a%20script%20start.md)

`:`　Begin a suite, divide slice boundaries or separate keys and values. [↗ 006](../book/006%20Where%20does%20a%20script%20start.md)

`compile`　Build a code object from source, a filename and a compilation mode. [↗ 007](../book/007%20From%20source%20code%20to%20bytecode.md)

`dis`　Inspect interpreter instructions for a function or code object. [↗ 007](../book/007%20From%20source%20code%20to%20bytecode.md)

`co_names`　Names referenced by a code object. [↗ 007](../book/007%20From%20source%20code%20to%20bytecode.md)

`+`　Add numbers or concatenate compatible sequences. [↗ 008](../book/008%20Where%20did%20the%20last%20batch%20go.md)

`-`　Subtract numbers or sets, or negate a number. [↗ 008](../book/008%20Where%20did%20the%20last%20batch%20go.md)

`*`　Multiply, repeat sequences or collect and expand arguments. [↗ 008](../book/008%20Where%20did%20the%20last%20batch%20go.md)

`/`　True division. In a signature it ends positional-only parameters. [↗ 008](../book/008%20Where%20did%20the%20last%20batch%20go.md)

`//`　Divide and round the quotient down. [↗ 008](../book/008%20Where%20did%20the%20last%20batch%20go.md)

`%`　Compute a remainder paired with floor division. [↗ 008](../book/008%20Where%20did%20the%20last%20batch%20go.md)

`**`　Raise to a power or unpack keyword arguments. [↗ 008](../book/008%20Where%20did%20the%20last%20batch%20go.md)

`round`　Round to a given precision. Exact halfway cases round to even for built-in numbers. [↗ 009](../book/009%20Why%20does%20the%20total%20cost%20look%20slightly%20off.md)

`abs`　Return the absolute value or magnitude. [↗ 009](../book/009%20Why%20does%20the%20total%20cost%20look%20slightly%20off.md)

`len`　Count elements. For text this counts code points. [↗ 010](../book/010%20How%20many%20lines%20are%20in%20the%20log.md)

`repr`　Show a debugging representation including escapes. [↗ 010](../book/010%20How%20many%20lines%20are%20in%20the%20log.md)

`escapes`　A backslash can introduce a special character in a string literal. [↗ 010](../book/010%20How%20many%20lines%20are%20in%20the%20log.md)

`f-string`　Evaluate expressions inside braces and format their values. [↗ 011](../book/011%20Putting%20a%20variable%20in%20a%20progress%20message.md)

`==`　Compare values for equality. [↗ 012](../book/012%20Will%20a%20request%20at%20the%20limit%20pass.md)

`!=`　Test inequality. [↗ 012](../book/012%20Will%20a%20request%20at%20the%20limit%20pass.md)

`>`　Require a larger value. [↗ 012](../book/012%20Will%20a%20request%20at%20the%20limit%20pass.md)

`<`　Require a smaller value. [↗ 012](../book/012%20Will%20a%20request%20at%20the%20limit%20pass.md)

`>=`　Include the lower endpoint. [↗ 012](../book/012%20Will%20a%20request%20at%20the%20limit%20pass.md)

`<=`　Include the upper endpoint. [↗ 012](../book/012%20Will%20a%20request%20at%20the%20limit%20pass.md)

`True`　The positive Boolean value. [↗ 012](../book/012%20Will%20a%20request%20at%20the%20limit%20pass.md)

`False`　The negative Boolean value. [↗ 012](../book/012%20Will%20a%20request%20at%20the%20limit%20pass.md)

`bool`　Convert a value to its truth value. [↗ 012](../book/012%20Will%20a%20request%20at%20the%20limit%20pass.md)

`and`　Stop at the first falsy operand, otherwise return the last. [↗ 013](../book/013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

`or`　Stop at the first truthy operand, otherwise return the last. [↗ 013](../book/013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

`not`　Invert a truth test. [↗ 013](../book/013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

`any`　Stop at the first truthy item. Empty input gives False. [↗ 013](../book/013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

`all`　Stop at the first falsy item. Empty input gives True. [↗ 013](../book/013%20How%20a%20default%20turns%20zero%20retries%20into%20three.md)

`None`　The singleton commonly used for absence or a missing return value. [↗ 014](../book/014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)

`is`　Compare identity. Use this for the None sentinel. [↗ 014](../book/014%20Telling%20None%20zero%20and%20the%20empty%20string%20apart.md)

`[]`　Create a list or select a key, index or slice. [↗ 015](../book/015%20Reading%20slices%20with%20two%20boundaries.md)

`split`　Divide text into a list using a delimiter or whitespace. [↗ 016](../book/016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

`strip`　Trim matching characters from both ends, defaulting to whitespace. [↗ 016](../book/016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

`join`　Insert the receiving string between text elements. [↗ 016](../book/016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

`lower`　Return lowercase text. [↗ 016](../book/016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

`upper`　Return uppercase text. [↗ 016](../book/016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

`casefold`　Normalize case for caseless comparisons. [↗ 016](../book/016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

`replace`　Return a copy with matching substrings replaced. [↗ 016](../book/016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

`startswith`　Test a prefix. [↗ 016](../book/016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

`endswith`　Test a suffix. [↗ 016](../book/016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

`lstrip`　Strip characters only at the beginning. [↗ 016](../book/016%20Splitting%20and%20rejoining%20a%20configuration%20line.md)

`list`　A mutable ordered sequence. list consumes its iterable. [↗ 017](../book/017%20When%20does%20a%20list%20change%20in%20place.md)

`append`　Add one item at the end in place and return None. [↗ 017](../book/017%20When%20does%20a%20list%20change%20in%20place.md)

`extend`　Append each item from an iterable. [↗ 017](../book/017%20When%20does%20a%20list%20change%20in%20place.md)

`pop`　Remove and return an item by index or mapping key. [↗ 017](../book/017%20When%20does%20a%20list%20change%20in%20place.md)

`sorted`　Return a new stable sorted list. [↗ 017](../book/017%20When%20does%20a%20list%20change%20in%20place.md)

`sort`　Sort a list in place and return None. [↗ 017](../book/017%20When%20does%20a%20list%20change%20in%20place.md)

`index`　Locate the first equal item or raise ValueError. [↗ 017](../book/017%20When%20does%20a%20list%20change%20in%20place.md)

`sum`　Accumulate a numeric iterable. [↗ 017](../book/017%20When%20does%20a%20list%20change%20in%20place.md)

`min`　Choose the smallest item. [↗ 017](../book/017%20When%20does%20a%20list%20change%20in%20place.md)

`max`　Choose the largest item. [↗ 017](../book/017%20When%20does%20a%20list%20change%20in%20place.md)

`tuple`　An immutable sequence which can still refer to mutable objects. [↗ 018](../book/018%20Why%20does%20a%20one%20item%20tuple%20need%20a%20comma.md)

`{}`　An empty mapping, a set or mapping display, or a formatting field depending on context. [↗ 019](../book/019%20Missing%20fields%20in%20dictionaries.md)

`dict`　Map unique hashable keys to values. [↗ 019](../book/019%20Missing%20fields%20in%20dictionaries.md)

`get`　Read a key with a fallback for absence only. [↗ 019](../book/019%20Missing%20fields%20in%20dictionaries.md)

`items`　View key and value pairs. [↗ 019](../book/019%20Missing%20fields%20in%20dictionaries.md)

`keys`　View the mapping's keys. [↗ 019](../book/019%20Missing%20fields%20in%20dictionaries.md)

`values`　View its values, including duplicates. [↗ 019](../book/019%20Missing%20fields%20in%20dictionaries.md)

`update`　Merge into the existing mapping. [↗ 019](../book/019%20Missing%20fields%20in%20dictionaries.md)

`setdefault`　Insert a default only if missing and return the resulting value. [↗ 019](../book/019%20Missing%20fields%20in%20dictionaries.md)

`in`　Test membership. Dictionaries test keys. [↗ 019](../book/019%20Missing%20fields%20in%20dictionaries.md)

`set`　A collection of distinct hashable values with no positional indexing. [↗ 020](../book/020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)

`&`　Intersect sets or perform bitwise AND. [↗ 020](../book/020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)

`|`　Combine sets, merge mappings with rightmost priority or form a type union. [↗ 020](../book/020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)

`add`　Insert a member into a set. [↗ 020](../book/020%20Finding%20duplicates%20and%20gaps%20with%20sets.md)

`copy`　Make an outer copy that retains references to nested objects. [↗ 021](../book/021%20Why%20did%20the%20backup%20change%20too.md)

`deepcopy`　Recursively copy a graph while tracking objects already copied. [↗ 021](../book/021%20Why%20did%20the%20backup%20change%20too.md)

`if`　Choose a branch or filter a comprehension. [↗ 022](../book/022%20Which%20matching%20rule%20wins.md)

`elif`　Test another condition after earlier tests failed. [↗ 022](../book/022%20Which%20matching%20rule%20wins.md)

`else`　Handle the alternative, normal loop exhaustion or successful completion of try. [↗ 022](../book/022%20Which%20matching%20rule%20wins.md)

`for`　Bind successive items from an iterable. [↗ 023](../book/023%20Tracking%20a%20growing%20list%20of%20results.md)

`range`　Represent integers from a start up to an excluded stop. [↗ 024](../book/024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)

`enumerate`　Yield counter and value pairs starting at zero unless overridden. [↗ 024](../book/024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)

`zip`　Group corresponding items. strict=True detects unequal lengths. [↗ 024](../book/024%20Page%20numbers%20start%20at%20one%20indexes%20at%20zero.md)

`while`　Repeat while a condition remains true. [↗ 025](../book/025%20Finding%20the%20exit%20from%20a%20while%20loop.md)

`+=`　Add and assign, possibly mutating a mutable target. [↗ 025](../book/025%20Finding%20the%20exit%20from%20a%20while%20loop.md)

`-=`　Subtract and assign. [↗ 025](../book/025%20Finding%20the%20exit%20from%20a%20while%20loop.md)

`*=`　Multiply and assign. [↗ 025](../book/025%20Finding%20the%20exit%20from%20a%20while%20loop.md)

`/=`　Divide and assign. [↗ 025](../book/025%20Finding%20the%20exit%20from%20a%20while%20loop.md)

`|=`　Update by union or bitwise OR. [↗ 025](../book/025%20Finding%20the%20exit%20from%20a%20while%20loop.md)

`//=`　Apply floor division and assign. [↗ 025](../book/025%20Finding%20the%20exit%20from%20a%20while%20loop.md)

`break`　Exit the innermost loop immediately. [↗ 026](../book/026%20Skip%20one%20item%20or%20stop%20the%20search.md)

`continue`　Skip the remainder of this iteration. [↗ 026](../book/026%20Skip%20one%20item%20or%20stop%20the%20search.md)

`try`　Protect statements that may raise an exception. [↗ 027](../book/027%20How%20exceptions%20change%20control%20flow.md)

`except`　Match an exception and handle it. [↗ 027](../book/027%20How%20exceptions%20change%20control%20flow.md)

`raise`　Signal an error or propagate one again. [↗ 027](../book/027%20How%20exceptions%20change%20control%20flow.md)

`ValueError`　An operation received an unacceptable value. [↗ 027](../book/027%20How%20exceptions%20change%20control%20flow.md)

`TypeError`　An operation received an incompatible type. [↗ 027](../book/027%20How%20exceptions%20change%20control%20flow.md)

`KeyError`　A required mapping key was absent. [↗ 027](../book/027%20How%20exceptions%20change%20control%20flow.md)

`Exception`　Common base for ordinary application errors. [↗ 027](../book/027%20How%20exceptions%20change%20control%20flow.md)

`finally`　Run cleanup as control leaves the protected construct. [↗ 028](../book/028%20Who%20releases%20resources%20when%20a%20read%20fails.md)

`close`　Release a stream's resources. [↗ 028](../book/028%20Who%20releases%20resources%20when%20a%20read%20fails.md)

`closed`　Inspect whether the stream is closed. [↗ 028](../book/028%20Who%20releases%20resources%20when%20a%20read%20fails.md)

`StringIO`　A text stream backed by memory. [↗ 028](../book/028%20Who%20releases%20resources%20when%20a%20read%20fails.md)

`def`　Define a function and bind its name. [↗ 029](../book/029%20When%20does%20a%20function%20run.md)

`return`　End a function call with a result, defaulting to None. [↗ 029](../book/029%20When%20does%20a%20function%20run.md)

`global`　Bind a name at module scope inside a function. [↗ 033](../book/033%20What%20does%20a%20name%20mean%20inside%20a%20function.md)

`nonlocal`　Rebind an existing name in an enclosing function. [↗ 034](../book/034%20How%20a%20closure%20remembers%20the%20last%20call.md)

`lambda`　Create a function from one expression. [↗ 040](../book/040%20The%20key%20function%20behind%20a%20sort.md)

`:=`　Bind a name and yield the assigned value in an expression. [↗ 041](../book/041%20What%20does%20the%20walrus%20operator%20save.md)

`match`　Select a branch by structural pattern. [↗ 042](../book/042%20Matching%20the%20shape%20of%20a%20message.md)

`case`　Specify a pattern and optional guard. [↗ 042](../book/042%20Matching%20the%20shape%20of%20a%20message.md)

`class`　Execute a class body and create a type. [↗ 043](../book/043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)

`__init__`　Initialize a newly created instance. [↗ 043](../book/043%20Why%20create%20two%20instances%20of%20the%20same%20class.md)

`self`　Conventional first parameter for an instance method. [↗ 044](../book/044%20Who%20supplies%20self%20in%20a%20method%20call.md)

`super`　Continue lookup after a class in the method resolution order. [↗ 046](../book/046%20Finding%20the%20next%20implementation%20with%20super.md)

`isinstance`　Check a type or subclass relationship. [↗ 047](../book/047%20One%20call%20different%20objects%20and%20behaviors.md)

`pass`　Do nothing where a statement is required. [↗ 049](../book/049%20What%20can%20an%20abstract%20class%20enforce.md)

`ABC`　Base class for abstract interfaces. [↗ 049](../book/049%20What%20can%20an%20abstract%20class%20enforce.md)

`abstractmethod`　Require a concrete override before ordinary instantiation. [↗ 049](../book/049%20What%20can%20an%20abstract%20class%20enforce.md)

`isabstract`　Check whether abstract methods remain unresolved. [↗ 049](../book/049%20What%20can%20an%20abstract%20class%20enforce.md)

`NotImplementedError`　Signal that a required operation has no implementation yet. [↗ 049](../book/049%20What%20can%20an%20abstract%20class%20enforce.md)

`iter`　Obtain an iterator. [↗ 050](../book/050%20How%20for%20uses%20iter%20and%20next.md)

`next`　Advance an iterator or supply an exhaustion default. [↗ 050](../book/050%20How%20for%20uses%20iter%20and%20next.md)

`yield`　Suspend a generator and deliver a value. [↗ 051](../book/051%20Where%20does%20execution%20resume%20after%20yield.md)

`@`　Apply a decorator at definition time. [↗ 053](../book/053%20Where%20does%20a%20decorated%20name%20point.md)

`wraps`　Preserve metadata on a wrapper. [↗ 053](../book/053%20Where%20does%20a%20decorated%20name%20point.md)

`with`　Manage entry and exit, including cleanup on exceptions. [↗ 055](../book/055%20What%20happens%20when%20a%20with%20block%20ends.md)

`contextmanager`　Turn a generator yielding once into a context manager. [↗ 055](../book/055%20What%20happens%20when%20a%20with%20block%20ends.md)

`__len__`　Implement length and a fallback truth test. [↗ 056](../book/056%20The%20special%20methods%20behind%20len%20and%20if.md)

`__bool__`　Implement an explicit truth test. [↗ 056](../book/056%20The%20special%20methods%20behind%20len%20and%20if.md)

`->`　Declare the expected return type. [↗ 057](../book/057%20What%20do%20type%20annotations%20guarantee.md)

`annotation`　Describe an expected type without automatically validating data. [↗ 057](../book/057%20What%20do%20type%20annotations%20guarantee.md)

`object`　Root base class for Python objects. [↗ 057](../book/057%20What%20do%20type%20annotations%20guarantee.md)

`Optional`　A type that also admits None. It does not supply a default. [↗ 058](../book/058%20Optional%20arguments%20and%20nullable%20values.md)

`TypedDict`　Describe expected keys and value types to a type checker. [↗ 059](../book/059%20Describing%20a%20dictionary%20with%20TypedDict.md)

`NotRequired`　Allow a TypedDict key to be absent. [↗ 059](../book/059%20Describing%20a%20dictionary%20with%20TypedDict.md)

`TypeVar`　Relate types across a generic signature. [↗ 060](../book/060%20Linking%20input%20and%20output%20with%20a%20type%20variable.md)

`Protocol`　Specify required operations by structure. [↗ 061](../book/061%20Expressing%20caller%20requirements%20with%20Protocol.md)

`...`　The Ellipsis literal, often a placeholder in interface declarations. [↗ 061](../book/061%20Expressing%20caller%20requirements%20with%20Protocol.md)

`dataclass`　Generate common methods from annotated fields. [↗ 062](../book/062%20Where%20do%20dataclass%20methods%20come%20from.md)

`field`　Customize one dataclass field. [↗ 062](../book/062%20Where%20do%20dataclass%20methods%20come%20from.md)

`default_factory`　Create a new default by calling a factory when needed. [↗ 062](../book/062%20Where%20do%20dataclass%20methods%20come%20from.md)

`mean`　Arithmetic average. [↗ 064](../book/064%20Which%20name%20does%20import%20introduce.md)

`median`　Middle value after sorting, averaging the middle pair for even numeric samples. [↗ 064](../book/064%20Which%20name%20does%20import%20introduce.md)

`__module__`　The defining module of a function or class. [↗ 065](../book/065%20Following%20a%20package%20path%20to%20a%20submodule.md)

`__package__`　Package context used for relative imports. [↗ 065](../book/065%20Following%20a%20package%20path%20to%20a%20submodule.md)

`modules`　The interpreter's mapping of loaded module names to objects. [↗ 070](../book/070%20Why%20a%20second%20import%20reuses%20the%20module.md)

`Path`　Represent filesystem paths and perform file operations. [↗ 071](../book/071%20Reading%20path%20components%20with%20pathlib.md)

`parent`　The path one level above. [↗ 071](../book/071%20Reading%20path%20components%20with%20pathlib.md)

`stem`　Filename without its final suffix. [↗ 071](../book/071%20Reading%20path%20components%20with%20pathlib.md)

`suffixes`　List filename extensions in order. [↗ 071](../book/071%20Reading%20path%20components%20with%20pathlib.md)

`with_suffix`　Return a path with its last suffix replaced. [↗ 071](../book/071%20Reading%20path%20components%20with%20pathlib.md)

`PurePosixPath`　Manipulate POSIX paths without accessing the filesystem. [↗ 071](../book/071%20Reading%20path%20components%20with%20pathlib.md)

`open`　Open a stream. Specify encoding for text and close it reliably. [↗ 072](../book/072%20Where%20does%20the%20next%20read%20begin.md)

`encode`　Convert text into bytes with a codec. [↗ 072](../book/072%20Where%20does%20the%20next%20read%20begin.md)

`decode`　Interpret bytes as text with a codec. [↗ 072](../book/072%20Where%20does%20the%20next%20read%20begin.md)

`BytesIO`　A binary stream in memory. [↗ 072](../book/072%20Where%20does%20the%20next%20read%20begin.md)

`TextIOWrapper`　Wrap a binary stream in a text codec. [↗ 072](../book/072%20Where%20does%20the%20next%20read%20begin.md)

`readline`　Read through the next newline or return empty at end of stream. [↗ 072](../book/072%20Where%20does%20the%20next%20read%20begin.md)

`read`　Consume up to a requested size or the rest of a stream. [↗ 072](../book/072%20Where%20does%20the%20next%20read%20begin.md)

`dumps`　Serialize to a JSON string in json, or bytes in pickle. [↗ 073](../book/073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)

`loads`　Reconstruct data from a serialized representation. Only unpickle trusted input. [↗ 073](../book/073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)

`ensure_ascii`　Control escaping of non-ASCII characters in JSON text. [↗ 073](../book/073%20What%20do%20the%20quotes%20in%20JSON%20contain.md)

`findall`　Collect nonoverlapping matches, returning captured groups when present. [↗ 074](../book/074%20Extracting%20an%20ID%20from%20a%20log%20with%20a%20regex.md)

`Logger`　Create and route log records. [↗ 075](../book/075%20Why%20is%20the%20log%20message%20missing.md)

`StreamHandler`　Write log records to a stream. [↗ 075](../book/075%20Why%20is%20the%20log%20message%20missing.md)

`addHandler`　Attach a handler to a logger. [↗ 075](../book/075%20Why%20is%20the%20log%20message%20missing.md)

`INFO`　Severity for routine progress. [↗ 075](../book/075%20Why%20is%20the%20log%20message%20missing.md)

`WARNING`　Severity for a condition worth attention. [↗ 075](../book/075%20Why%20is%20the%20log%20message%20missing.md)

`DEBUG`　Severity for detailed diagnostic events. [↗ 075](../book/075%20Why%20is%20the%20log%20message%20missing.md)

`setLevel`　Set a minimum severity threshold. [↗ 075](../book/075%20Why%20is%20the%20log%20message%20missing.md)

`info`　Submit a routine event. [↗ 075](../book/075%20Why%20is%20the%20log%20message%20missing.md)

`warning`　Submit a warning event. [↗ 075](../book/075%20Why%20is%20the%20log%20message%20missing.md)

`Formatter`　Describe how a log record becomes text. [↗ 075](../book/075%20Why%20is%20the%20log%20message%20missing.md)

`setFormatter`　Attach a formatter to a handler. [↗ 075](../book/075%20Why%20is%20the%20log%20message%20missing.md)

`getvalue`　Read the contents of an in-memory buffer. [↗ 075](../book/075%20Why%20is%20the%20log%20message%20missing.md)

`astimezone`　Convert a timestamp to another zone while preserving the instant. [↗ 076](../book/076%20One%20instant%20two%20calendar%20dates.md)

`isoformat`　Produce a standardized date or time string. [↗ 076](../book/076%20One%20instant%20two%20calendar%20dates.md)

`timezone`　Represent a fixed offset from UTC. [↗ 076](../book/076%20One%20instant%20two%20calendar%20dates.md)

`timedelta`　Represent a duration. [↗ 076](../book/076%20One%20instant%20two%20calendar%20dates.md)

`datetime`　Represent a calendar date and time with optional timezone information. [↗ 076](../book/076%20One%20instant%20two%20calendar%20dates.md)

`Counter`　Count occurrences by key. [↗ 077](../book/077%20The%20most%20frequent%20tool%20and%20the%20first%20tool.md)

`most_common`　Return frequent keys and counts in descending order. [↗ 077](../book/077%20The%20most%20frequent%20tool%20and%20the%20first%20tool.md)

`urlsplit`　Separate a URL into components. [↗ 078](../book/078%20What%20happens%20to%20in%20a%20search%20query.md)

`urlencode`　Encode query fields into a URL-safe string. [↗ 078](../book/078%20What%20happens%20to%20in%20a%20search%20query.md)

`parse_qs`　Parse query parameters into lists of values. [↗ 078](../book/078%20What%20happens%20to%20in%20a%20search%20query.md)

`Request`　Prepare an HTTP request without sending it. [↗ 079](../book/079%20When%20is%20an%20HTTP%20request%20actually%20sent.md)

`add_header`　Attach a header field. [↗ 079](../book/079%20When%20is%20an%20HTTP%20request%20actually%20sent.md)

`get_method`　Read the request method. [↗ 079](../book/079%20When%20is%20an%20HTTP%20request%20actually%20sent.md)

`execute`　Run one SQL statement with optional parameters. [↗ 083](../book/083%20Who%20fills%20in%20SQL%20placeholders.md)

`connect`　Open a database connection. [↗ 083](../book/083%20Who%20fills%20in%20SQL%20placeholders.md)

`executemany`　Execute one parameterized operation for multiple rows. [↗ 083](../book/083%20Who%20fills%20in%20SQL%20placeholders.md)

`fetchall`　Collect all remaining result rows. [↗ 083](../book/083%20Who%20fills%20in%20SQL%20placeholders.md)

`fetchone`　Read one row or None when exhausted. [↗ 083](../book/083%20Who%20fills%20in%20SQL%20placeholders.md)

`commit`　Finalize the current transaction. [↗ 084](../book/084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md)

`rollback`　Undo pending transactional changes. [↗ 084](../book/084%20Using%20two%20reads%20to%20see%20transaction%20boundaries.md)

`ThreadPoolExecutor`　Run submitted functions in a pool of threads. [↗ 086](../book/086%20Collecting%20results%20from%20a%20thread%20pool.md)

`map`　Apply a callable across inputs and iterate results in input order. [↗ 086](../book/086%20Collecting%20results%20from%20a%20thread%20pool.md)

`async`　Declare an asynchronous operation. [↗ 088](../book/088%20When%20does%20a%20coroutine%20start%20running.md)

`await`　Suspend as needed until an awaitable delivers its result. [↗ 088](../book/088%20When%20does%20a%20coroutine%20start%20running.md)

`sleep`　Pause execution. asyncio.sleep lets other tasks run when awaited. [↗ 088](../book/088%20When%20does%20a%20coroutine%20start%20running.md)

`gather`　Wait for multiple awaitables and collect results in argument order. [↗ 089](../book/089%20Waiting%20for%20tasks%20with%20gather.md)

`Queue`　Coordinate producers and consumers through a FIFO queue. [↗ 090](../book/090%20Who%20takes%20a%20task%20from%20the%20queue.md)

`put_nowait`　Insert without waiting or raise Full. [↗ 090](../book/090%20Who%20takes%20a%20task%20from%20the%20queue.md)

`get_nowait`　Remove without waiting or raise Empty. [↗ 090](../book/090%20Who%20takes%20a%20task%20from%20the%20queue.md)

`task_done`　Acknowledge one unit of finished work. [↗ 090](../book/090%20Who%20takes%20a%20task%20from%20the%20queue.md)

`qsize`　Inspect queue size. It may change immediately under concurrency. [↗ 090](../book/090%20Who%20takes%20a%20task%20from%20the%20queue.md)

`exp`　Raise Euler's number to a power. [↗ 096](../book/096%20From%20candidate%20scores%20to%20the%20next%20token.md)

`sqrt`　Compute a square root. [↗ 097](../book/097%20How%20embedding%20directions%20capture%20similarity.md)

`find`　Find a substring's position or return negative one. [↗ 108](../book/108%20Tracing%20a%20citation%20to%20the%20original%20sentence.md)

`assert`　Check an invariant in debug builds. Do not use for access control. [↗ 113](../book/113%20Following%20calls%20from%20entry%20point%20to%20data%20source.md)

`__traceback__`　A chain of execution frames attached to an exception. [↗ 115](../book/115%20Finding%20the%20error%20in%20a%20traceback.md)

`extract_tb`　Summarize traceback frames in call order. [↗ 115](../book/115%20Finding%20the%20error%20in%20a%20traceback.md)

`unified_diff`　Generate a line-oriented patch with context. [↗ 116](../book/116%20Spotting%20behavior%20changes%20in%20a%20Git%20diff.md)

`lru_cache`　Memoize recent calls using a bounded least-recently-used cache when configured. [↗ 118](../book/118%20Finding%20repeated%20work%20with%20cache%20statistics.md)

`cache_info`　Read hit, miss and size statistics. [↗ 118](../book/118%20Finding%20repeated%20work%20with%20cache%20statistics.md)

## Engineering index

- [127 Bytes in memory and files on disk](../book/127%20Bytes%20in%20memory%20and%20files%20on%20disk.md) · `bytes`　An immutable byte sequence. Indexing yields an integer from 0 to 255. Slicing yields bytes.

- [128 Linux paths and working directories](../book/128%20Linux%20paths%20and%20working%20directories.md) · `posixpath.join`　Join POSIX components. An absolute component discards preceding components.

- [129 Linux pipes and exit codes](../book/129%20Linux%20pipes%20and%20exit%20codes.md) · `subprocess.run`　Start a child and wait for completion. Inspect returncode separately from captured output.

- [130 From a script to a command-line question](../book/130%20From%20a%20script%20to%20a%20command%20line%20question.md) · `ArgumentParser`　Declare CLI arguments. parse_args returns a namespace populated from matching tokens.

- [131 A queue for shortest dependency paths](../book/131%20A%20queue%20for%20shortest%20dependency%20paths.md) · `deque.popleft`　Remove and return the leftmost element. An empty deque raises IndexError.

- [132 Closure cells in bytecode](../book/132%20Closure%20cells%20in%20bytecode.md) · `co_freevars`　Names of free variables in a code object, ordered like the function's closure cells.

- [133 Binding tool arguments with inspect](../book/133%20Binding%20tool%20arguments%20with%20inspect.md) · `Signature.bind`　Match supplied arguments to a signature and return BoundArguments without calling the body.

- [134 Environments and dependency constraints](../book/134%20Environments%20and%20dependency%20constraints.md) · `max(default=…)`　Provide a fallback for an empty iterable. Otherwise choose the greatest item under the ordering.

- [135 Adapters and dependency injection](../book/135%20Adapters%20and%20dependency%20injection.md) · `fetch()`　Here fetch is a parameter receiving a callable. The parentheses trigger execution.

- [136 Streaming APIs and message boundaries](../book/136%20Streaming%20APIs%20and%20message%20boundaries.md) · `bytes.partition`　Split at the first separator and return the prefix, separator and remainder.

- [137 Unique constraints and duplicate writes](../book/137%20Unique%20constraints%20and%20duplicate%20writes.md) · `ON CONFLICT`　Select a policy for a matching uniqueness conflict. This statement skips the conflicting insert.

- [138 Vector shapes and embedding lookup](../book/138%20Vector%20shapes%20and%20embedding%20lookup.md) · `zip(strict=True)`　Require equal lengths when consuming the iterables. Mismatched lengths raise ValueError.

- [139 Local inference and output projection](../book/139%20Local%20inference%20and%20output%20projection.md) · `max(key=…)`　The key function computes comparison values. The winner is an original input item.

- [140 Model SDK response adapters](../book/140%20Model%20SDK%20response%20adapters.md) · `SimpleNamespace`　Build a small attribute container from keywords without validating fields.

- [141 Writing an agent observation loop](../book/141%20Writing%20an%20agent%20observation%20loop.md) · `for…else`　Run the else suite after natural exhaustion. A break skips it.

- [142 Choosing prompt context](../book/142%20Choosing%20prompt%20context.md) · Only eight evidence tokens remain. Should the assistant keep an older example or the current error? Identify mandatory instructions first.

- [143 Memory isolation and expiry](../book/143%20Memory%20isolation%20and%20expiry.md) · `Composite key`　Pair the user and repository in one immutable tuple to identify a memory record.

- [144 MCP client and server roles](../book/144%20MCP%20client%20and%20server%20roles.md) · `jsonrpc`　Identify the JSON-RPC version. Separate fields specify tool name and request identity.

- [145 Skill manifests and capabilities](../book/145%20Skill%20manifests%20and%20capabilities.md) · `Set difference`　Remove granted rights from requirements to reveal missing permissions.

- [146 Vector retrieval with an evidence threshold](../book/146%20Vector%20retrieval%20with%20an%20evidence%20threshold.md) · `Retrieval threshold`　Admit a candidate only if its score clears the cutoff. Changing it leaves ranking intact.

- [147 Versioned handoffs between agents](../book/147%20Versioned%20handoffs%20between%20agents.md) · A writer submits a revision while the review refers to an older draft. Can two successful tasks be merged?

- [148 Reading framework scheduling through state graphs](../book/148%20Reading%20framework%20scheduling%20through%20state%20graphs.md) · `Reducer`　A function combining prior state with a delta. Different fields may use different rules.

- [149 Previewing browser and file actions](../book/149%20Previewing%20browser%20and%20file%20actions.md) · `Unique locator`　Read a candidate only when exactly one exists. Refine the locator on zero or multiple matches.

- [150 Locating edits with the AST](../book/150%20Locating%20edits%20with%20the%20AST.md) · `ast.parse`　Parse source into a syntax tree without executing top-level code.

- [151 Binding approval to a specific edit](../book/151%20Binding%20approval%20to%20a%20specific%20edit.md) · `Single-use grant`　Consume a grant on acceptance. A separate receipt records whether the operation happened.

- [152 Checkpoints and failure recovery](../book/152%20Checkpoints%20and%20failure%20recovery.md) · `Checkpoint`　A resume position kept separately from actual completion receipts.

- [153 Evaluation sets and false approvals](../book/153%20Evaluation%20sets%20and%20false%20approvals.md) · `False approval`　An expected denial that actually passed. Count it separately from false rejection.

- [154 Ordering web and desktop events](../book/154%20Ordering%20web%20and%20desktop%20events.md) · `Request ID`　Give each request a fresh ID and commit only replies matching the active view.

- [155 Deployment and tail latency](../book/155%20Deployment%20and%20tail%20latency.md) · `Nearest rank`　Multiply the quantile by sample count and round upward for a one-based position.

- [156 Following entry points in an open-source package](../book/156%20Following%20entry%20points%20in%20an%20open%20source%20package.md) · `tomllib.loads`　Parse TOML text into a dictionary. Table names introduce nested keys.

- [157 Reviewing an AI-generated change](../book/157%20Reviewing%20an%20AI%20generated%20change.md) · `frozenset`　Create an immutable set for a fixed scope within the task.

- [158 Closing the repair loop](../book/158%20Closing%20the%20repair%20loop.md) · Moving from CLI answers to code changes requires independent verification. Represent two candidate patches as functions and rehearse delivery in memory.
