# Stateless

> [Effect Management](44_Effects--Effect_Management.md#library-effect-management)
> introduced library Effect systems.
> The [Stateless](https://github.com/suned/stateless) library
> implements an Effect Management System (EMS).

The easiest things to forget about a function are its Effects:
how it changes its environment, what it needs from its environment,
and how it can fail.
Stateless writes the Effects into the function's type.

The type checker verifies that every function either handles each Effect or declares it in its own signature.
If you forget to declare an Effect, the check fails.
If you forget to supply a dependency, the check fails.
Those two checks enforce the Effect tracking and the delayed binding of a full EMS.

Stateless implements Effects using generators.
[Generators](45_Effects--Generators.md) covers:

- The three-parameter `Generator` annotation
- A driver that answers a generator's requests one `send()` at a time
- `yield from`, which composes generators and evaluates to the inner generator's return value

An Effect's type declares three things: the dependencies the Effect needs,
the ways it can fail, and the result it produces.
The Effect yields its requests for dependencies and its failures,
and it returns its result.

My understanding of Effects came from work with Bill Frasure and James Ward as we created [Effect Oriented Programming](https://effectorientedprogramming.com/).
Some of the examples in this chapter and the next derive from that book.

## The Effect Type

Stateless describes every Effect with one type, which has three type parameters:

```python
Effect[A, E, R]
```

Those three parameters carry the Effect information,
as the three type parameters of `ZIO` do in [Effect Management](44_Effects--Effect_Management.md#zio):

- `A` is what the Effect needs, an *Ability*.
- `E` is its failure (error) type.
- `R` is what it produces, its result.

Stateless uses the word Effect for the whole description a function returns.
That description declares the Effects that [Effect Management](44_Effects--Effect_Management.md#what-is-an-effect)
defines: the function's Abilities in `A` and its failures in `E`.

An Effect yields an Ability to ask for what it needs,
and it yields an exception to report a failure.
This chapter calls `A` the *Ability channel* and `E` the *error channel*.
Both are parts of the Effect's [yield channel](45_Effects--Generators.md#annotating-a-generator).
The Effect returns its result, of type `R`, on its return channel.

The Ability that asks for a dependency is [`Need`](#declaring-a-dependency).
An Effect that uses a `Console` yields a `Need[Console]` to request one,
and `supply()` answers that request with a `Console`.
`A` is the type of the request, `Need[Console]`:

```python
Effect[Need[Console], KeyError, None]
```

This Effect needs a `Console`, can fail with a `KeyError`, and produces `None`.

Although you can write the full `Effect` signature each time,
the library provides three aliases for the most common cases.
Each one takes the type parameters it uses and leaves out the rest:

| Alias | Full signature | Meaning |
|---|---|---|
| `Success[R]` | `Effect[Never, Never, R]` | Needs nothing, cannot fail, produces `R` |
| `Depend[A, R]` | `Effect[A, Never, R]` | Needs `A`, cannot fail, produces `R` |
| `Try[E, R]` | `Effect[Never, E, R]` | Needs nothing, can fail with `E`, produces `R` |

`Never` stands in for each parameter an alias leaves out.
`Never` is Python's *bottom type*:
it has no values and is a subtype of every other type.

## The Simplest Effect

The simplest Effect is the trivial case:
the Effect that a [pure function](40_Functional--Foundations.md#pure-functions)
returns.
`success()` wraps a value in such an Effect, and `run()` executes it:

```python
# simplest_effect.py
from stateless import Success, run, success

def double(n: int) -> Success[int]:
    return success(n * 2)

print(run(double(21)))
#: 42
```

`Success` is the alias from the table.
`Success[int]` says `double()` is pure.
`double()` computes its result from its argument, and it cannot fail.

`success()` is a function that builds an Effect of that type.
It exists for yield-free functions like `double()`.
`double()` contains no `yield`, so it is an ordinary function.
Python decides generator-function status from the body alone.
A `yield` in the body makes a function a generator function.
`double()` calls `success()` and returns the Effect that `success()` builds,
the way an ordinary function returns a list.
The annotation describes that returned object.

In a generator function, the value after `return` is the Effect's result,
of type `R`.
`return success(value)` there makes the result a `Success[R]` where the signature expects an `R`,
so the type checker rejects that `return`.

`run()` is the Stateless library's driver,
similar to [`drive()`](45_Effects--Generators.md#a-generator-is-a-description).
`run()` primes the Effect, drives it to completion, and returns the result.

The Effect that `success()` builds is an instance of the library's `SuccessEffect` class:

```python
# success_effect.py
from collections.abc import Generator
from stateless import success

effect = success(42)
print(effect)
#: SuccessEffect(value=42)
print(isinstance(effect, Generator))
#: True
try:
    next(effect)
except StopIteration as stop:
    print(stop.value)
#: 42
```

`SuccessEffect` is a frozen data class whose `value` field holds the result.
It inherits from `Generator`,
and [`Effect` is an alias for a `Generator`](#the-effect-definition),
so a `SuccessEffect` satisfies `Success[int]`.
The class implements the generator protocol with two methods of its own,
`send()` and `throw()`, which `Generator` requires of a subclass.
Its `send()` raises `StopIteration` carrying `value`.
`next(effect)` calls `send(None)`,
so the first step ends the Effect and delivers `42`.
`run()` drives any object that implements the generator protocol,
and it gets a `SuccessEffect`'s result on that first step.

## One Effect at a Time

[Effect Management](44_Effects--Effect_Management.md#what-is-an-effect)
defines three kinds of Effect: a side cause, a side effect, and an exception.
`double()` is the trivial case, with zero Effects to declare.
Each of the next three functions has one Effect, a different kind in each.

### A Side Cause

Reading a random number is a side cause.
`roll()` returns a number that a `random.Random` produces:

```python
# side_cause.py
import random
from stateless import Depend, Need, need, run, supply

def roll() -> Depend[Need[random.Random], int]:
    rng = yield from need(random.Random)
    return rng.randint(1, 6)

bound = supply(random.Random(47))(roll)
print(run(bound()), run(bound()))
#: 3 1
```

`roll()` uses an object created elsewhere,
so the `random.Random` is a dependency.
[`need(random.Random)`](#declaring-a-dependency) requests that object,
and `Need[random.Random]` in the return type declares the request.
[`supply()`](#supplying-the-dependency) wraps `roll()` in a new function,
`bound`, that answers the request with an instance whose seed is `47`.

The two `run(bound())` calls are identical, yet they return different numbers.
`roll()` returns the number it reads from the `random.Random`,
which produces a new number at each `randint()` call.
A side cause makes a function unpredictable:
the same call returns different results.
Here the seed determines the sequence, so the program always prints `3 1`.

### A Side Effect

Writing to standard output is a side effect.
`display()` writes its argument to standard output through a `Console`:

```python
# side_effect.py
from stateless import Depend, Need, need, run, supply
from stateless.console import Console

def display(n: int) -> Depend[Need[Console], None]:
    console = yield from need(Console)
    console.print(n)

bound = supply(Console())(display)
run(bound(42))
#: 42
```

The `print()` method of Stateless's `Console` class calls the built-in `print()`.
`display()` declares its side effect in the form `roll()` uses for its side cause,
a `Need` in the Ability channel.
A `Need` declares that a function uses an object.
The function's body reads from that object, as `roll()` does, or writes to it,
as `display()` does.

### A Failure

The third kind of Effect is an exception.
In `inverse()`, `1 / n` raises a `ZeroDivisionError` when `n` is zero:

```python
# failure.py
from exceptions import expect
from stateless import run, throws

@throws(ZeroDivisionError)
def inverse(n: int) -> float:
    return 1 / n

print(run(inverse(4)))
#: 0.25
expect(ZeroDivisionError, run, inverse(0))
#: [ZeroDivisionError] division by zero
```

[`@throws(ZeroDivisionError)`](#declaring-a-failure-with-throws)
declares that exception as a failure.
The decorator changes the return type of `inverse()` from `float` to `Try[ZeroDivisionError, float]`,
with `ZeroDivisionError` in the error channel.
When the body raises a `ZeroDivisionError`,
`@throws` catches the exception and yields it as the Effect's failure.
`run()` receives the failure of `inverse(0)` and raises it as an ordinary exception.

## Declaring a Dependency

`plain_greet()` calls the built-in `print()`:

```python
# untyped_greet.py
def plain_greet(name: str) -> None:
    print(f"Hello, {name}!")
```

The body writes to standard output, a side effect the signature leaves out.
A caller must capture stdout to redirect the output or to test the function.

Stateless does [dependency injection](11_Techniques--Testing.md#random-numbers)
with `Need`.
A `Need` is a request for an instance,
and code outside the requesting function answers the `Need`.
`need(SomeClass)` is an Effect that produces an instance of `SomeClass`:

```python
# utils/greeter.py
from stateless import Depend, Need, need

class Console:
    def print(self, message: str) -> None:
        print(message)

def greet(name: str) -> Depend[Need[Console], None]:
    console = yield from need(Console)
    console.print(f"Hello, {name}!")
```

Compared with `plain_greet()`,
the call to the built-in `print()` moves out of the function body and into `Console.print()`.
`greet()` requests a `Console` and calls the `print()` method of the instance it receives,
so the code that answers the request decides where the greeting goes.

`Depend[Need[Console], None]` declares the dependency.
To run `greet()`, a caller now has two options: supply a `Console`,
or declare `Need[Console]` in its own signature and pass the Ability to its caller.
A caller that does neither fails the type check.

`greeter.py` lives in `utils/` because both this chapter and [Stateless in Practice](47_Effects--Stateless_in_Practice.md)
import it.
`greeter.py` defines its own `Console`,
rather than using the one Stateless provides,
to show that a dependency is an ordinary class.

Two details in `greeter.py` matter:

1. `greet()` contains `yield from`, so it is a generator function.
   Calling it builds the Effect its signature declares.
2. `console` is of type `Console`,
   so the type checker verifies each `console.print()` call against `Console.print()`'s signature.
   `console` has that type before anything supplies an instance.

### The Effect Definition

The first detail depends on the definition of `Effect`,
which is an alias for a `Generator`:

```python
Effect: TypeAlias = Generator[A | E, Any, R]
```

The `Generator` yields either an Ability `A` or an exception `E`,
and eventually returns a result `R`.
The `Effect[Need[Console], KeyError, None]` from [The Effect Type](#the-effect-type)
becomes:

```python
Generator[Need[Console] | KeyError, Any, None]
```

`A` and `E` share the first type parameter.
`R` is the third.
A union with `Never` is the same type as the union without `Never`.
`Depend[Need[Console], None]`, whose `E` is `Never`,
is therefore `Generator[Need[Console], Any, None]`.

The `A | E` union lists requests and failures alike.
Two bounds on the library's type variables tell them apart.
`A`'s bound is `Ability[Any]`, and `E`'s bound is `Exception`.
`Console` is not an `Ability`,
so the type checker rejects `Effect[Console, KeyError, None]`.

At runtime, the driver tells a request from a failure with `case Exception() as error`.
A yielded value that matches `Exception` is a failure.
Everything else is an Ability request.

The two bounds, `Ability[Any]` and `Exception`, overlap.
A class that subclasses both satisfies each bound,
and at runtime it counts as a failure.
The listings here keep requests and failures in separate classes.

The second type parameter is `Any`.
It is the `SendType` of [Generators](45_Effects--Generators.md#annotating-a-generator):
the type a `yield` expression produces inside the generator.

### Why `yield from`

The request in `greet()` reads `console = yield from need(Console)`,
not `console = yield Need(Console)`.
The `Any` in the definition of `Effect` is the reason.

A generator has one `SendType`, which covers every `yield` in its body.
An Effect needs a different answer for each request:

- A `yield` that requests a `Need[Console]` should get back a `Console`.
- A `yield` that requests a second dependency, a `Need[Log]`,
  should get back a `Log`.

If you set the `SendType` to `Console`,
the type checker gives `yield Need(Log)` the type `Console`.
So the `SendType` is `Any`, which accepts every answer unchecked.

The type of a bare `yield` expression is that `SendType`, `Any`.
The type of a `yield from` expression is the inner generator's `ReturnType`,
so the type checker infers the answer's type.
`need(Console)` builds a small generator that makes one request,
so its `ReturnType` can be a specific type.
`need()` returns `Depend[Need[T], T]`,
which expands to `Generator[Need[T], Any, T]`.
Calling `need(Console)` binds `T` to `Console`,
so `console` takes its type from that `ReturnType`,
not from the `Any` in the `SendType`.
That is the second detail: to the type checker, `console` is a `Console`.

For that reason every request in this chapter uses `yield from` rather than `yield`,
and each custom Ability in [Abilities Are Not Special](47_Effects--Stateless_in_Practice.md#abilities-are-not-special)
gets a small function like `need()`.

## Nothing Runs Yet

Calling `greet()` returns a generator before any line of its body runs:

```python
# describe_only.py
from greeter import greet

print(type(greet("Alice")))
#: <class 'generator'>
```

`greet("Alice")` builds a description of a greeting.
This is the [description/execution split](44_Effects--Effect_Management.md#description-execution-split).
A language with built-in Effects transfers execution from the line that requests an Effect to a handler.
Stateless is ordinary Python,
so a function body's `console.print()` calls the method,
and no library code runs in between.
A library acts only on objects handed to it,
so the request for a `Console` must be an object the function hands out.
Driving `greet()` with `next()` and `send()` shows that object,
the way [Generators](45_Effects--Generators.md#annotating-a-generator)
drives `interview()`:

```python
# hand_driven.py
from greeter import Console, greet

description = greet("Alice")
request = next(description)
print(f"{type(request).__name__}, {request.t.__name__}")
#: Need, Console
try:
    description.send(Console())
except StopIteration:
    print("greet() finished")
#: Hello, Alice!
#: greet() finished
```

`Need` is a frozen data class whose `t` field holds the requested class.
`need(Console)` builds a small generator that yields a `Need[Console]`,
and `yield from` passes that `Need` out of `greet()`'s body.
At that point `greet()` is suspended at its `yield from`,
so its `console.print()` call has yet to run.
`send(Console())` answers the request.
The `yield from` evaluates to that instance,
and `greet()` binds it to `console`.
The body prints the greeting and finishes, so `send()` raises `StopIteration`.

## Supplying the Dependency

`supply()` sends that answer for you.
It provides an instance to the `Need` that asks for it:

```python
# supply_console.py
from greeter import Console, greet
from stateless import run, supply

bound = supply(Console())(greet)
run(bound("Alice"))
#: Hello, Alice!
```

Those two lines do three things:

1. `supply(Console())` builds a [handler](44_Effects--Effect_Management.md#handlers),
   an object that answers `Need[Console]` with that instance.
2. Calling the handler on `greet` returns a new function `bound` that answers the requests `greet()` makes.
3. Calling that function with `"Alice"` builds a fully supplied Effect,
   which `run()` executes.

Supplying the `Console` changes the type:

```python
# reveal_bound.py
from typing import reveal_type
from greeter import Console, greet
from stateless import supply

bound = supply(Console())(greet)

if __name__ == "__main__":
    reveal_type(greet)
    reveal_type(bound)
```

The type checker reports the static type of a `reveal_type()` argument.
At runtime, `reveal_type()` prints only the class of its argument
(`function`, here) to standard error,
so the static types come from `ty check reveal_bound.py`:

```text
info[revealed-type]: Revealed type
 --> reveal_bound.py:9:17
  |
9 |     reveal_type(greet)
  |                 ^^^^^ `def greet(name: str) ->
  |                       Generator[Need[Console], Any, None]`

info[revealed-type]: Revealed type
  --> reveal_bound.py:10:17
   |
10 |     reveal_type(bound)
   |                 ^^^^^ `(name: str) -> Generator[Never, Any, None]`
```

`ty` shows `greet` as a `def` with its name.
`bound` is a function that `supply()` built,
so `ty` shows its signature with no name.
The two revealed types are the expanded forms of `Depend[Need[Console], None]` and `Success[None]`.
The first type parameter of the return type is `Need[Console]` for `greet` and `Never` for `bound`,
the `Never` from the alias table.

Handling an Ability *subtracts* it from the type.
Here the subtraction empties the Ability channel.
`greet()` declares one Ability and cannot fail, so `bound` returns a `Success`.
One `supply()` call binds an implementation and satisfies the type checker.

## Forgetting to Supply

Here, `run()` receives an Effect that still needs a `Console`:

```python
# unsupplied.py
from exceptions import expected
from greeter import greet
from stateless import run
from stateless.errors import MissingAbilityError

with expected(MissingAbilityError):
    run(greet("Alice"))  # type: ignore
#: [MissingAbilityError] Need(t=<class 'greeter.Console'>)
```

At runtime, `run()` raises a `MissingAbilityError` that shows the unanswered `Need`.
The `# type: ignore` comment silences the type checker's report.
If you remove the comment, `ty` rejects the program before it runs:

```text
error[invalid-argument-type]: Argument to function `run` is incorrect
 --> unsupplied.py:8:9
  |
8 |     run(greet("Alice"))
  |         ^^^^^^^^^^^^^^ Expected
  |         `Generator[Async | Exception, Any, Unknown]`, found
  |         `Generator[Need[Console], Any, None]`
```

In Stateless, an unsupplied dependency is a type error,
not a production incident.
The type checker reports the omission before any test exercises the path or any reviewer notices it.

The expected type in that message names `Async` and `Exception`:

- `Async` is a built-in [Ability for asynchronous work](#waiting-on-a-coroutine),
  which `run()` handles on its own.
- `Exception` covers every failure an Effect declares,
  the subject of [The Error Channel](#the-error-channel).

`run()` accepts an Effect whose yield channel has narrowed to those two,
which are all that remain once you supply every other Ability.
`greet("Alice")` still has `Need[Console]`, so it fails type checking.

## Swapping the Implementation

`Need` creates a delayed binding,
so different runs can bind different implementations.
For example, a test binds a `Console` that records instead of printing:

```python
# recorder.py
from dataclasses import dataclass, field
from typing import override
from greeter import Console

@dataclass
class Recorder(Console):
    messages: list[str] = field(default_factory=list)
    @override
    def print(self, message: str) -> None:
        self.messages.append(message)
```

The test supplies a `Recorder` where `greet()` asks for a `Console`:

```python
# test_greeter.py
from greeter import Console, greet
from recorder import Recorder
from stateless import as_type, run, supply

def test_greet() -> None:
    recorder = Recorder()
    console = as_type(Console)(recorder)
    run(supply(console)(greet)("Alice"))
    assert recorder.messages == ["Hello, Alice!"]
```

The test captures nothing from stdout and mocks nothing.
It supplies a different `Console`.
`greet()` stays as written,
since its body requests a `Console` and leaves the choice of implementation to `supply()`.
`supply()` answers every matching request in the Effect's run with the same instance,
so the test reads the messages back out of `recorder` afterward.

`as_type(Console)` is the only extra call in that test.
It tells the type checker to treat `recorder` as a `Console`,
and at runtime it returns its argument.
`supply()` requires `as_type()` because it reads the Ability from the static type of its argument.
To the type checker, a bare `supply(recorder)` answers `Need[Recorder]`,
whereas `greet()` asks for `Need[Console]`.
At runtime, `supply()` matches the request with `isinstance()`,
which accepts `recorder` because `Recorder` derives from `Console`.

## Effects Propagate

A function that calls an effectful function becomes effectful.
`greet_all()` must declare `Need[Console]` although no `Console` appears in its body:

```python
# greet_all.py
from stateless import Depend, Need, need, run, supply

class Console:
    def print(self, message: str) -> None:
        print(message)

def greet(name: str) -> Depend[Need[Console], None]:
    console = yield from need(Console)
    console.print(f"Hello, {name}!")

def greet_all(
    names: list[str]
) -> Depend[Need[Console], None]:
    for name in names:
        yield from greet(name)

if __name__ == "__main__":
    run(supply(Console())(greet_all)(["Alice", "Bob"]))
#: Hello, Alice!
#: Hello, Bob!
```

The listing repeats `Console` and `greet()` rather than importing them from `greeter.py`,
so one listing holds every function between the request and `supply()`.

Effects propagate the way `async` does.
An `async` function's callers must also be `async`,
all the way to `asyncio.run()`.
A `Depend` function's callers must also declare the Ability,
all the way to `supply()`.
The difference is that you can declare as many Abilities as you like.

You declare the Ability in the annotation,
and the type checker verifies the declaration.
If you annotate `greet_all()` as pure, the type checker reports the mismatch:

```python
# undeclared_need.py
from greet_all import greet
from stateless import Success

def greet_all(names: list[str]) -> Success[None]:
    for name in names:
        yield from greet(name)  # type: ignore
```

If you remove the `# type: ignore`, `ty` reports:

```text
error[invalid-yield]: Yield expression type does not match annotation
 --> undeclared_need.py:7:20
  |
5 | def greet_all(names: list[str]) -> Success[None]:
  |                                    ------------- Function annotated
  |                                    with yield type `Never` here
6 |     for name in names:
7 |         yield from greet(name)
  |                    ^^^^^^^^^^^ expression of type `Need[Console]`,
  |                    expected `Never`
```

An annotation cannot declare a function pure while its body yields from an impure one.
The type checker compares the annotation with the type of each value the body yields.
A body that calls the built-in `print()` performs an Effect directly.
[That Effect stays outside the check](47_Effects--Stateless_in_Practice.md#nothing-stops-an-undeclared-effect).

## Retrofitting an Effect

A working program often gains an Effect late:
a function deep in a call chain starts to write a log.
The second exercise in [Effect Management](44_Effects--Effect_Management.md#exercises)
has you make that change in a program that passes its dependencies as parameters.
You then count how many of the signatures that declare the `Log` use it.
Here is that change in Stateless:

```python
# audit_log.py
from dataclasses import dataclass, field
from greeter import Console, greet
from stateless import Depend, Need, need, run, supply

@dataclass
class Log:
    entries: list[str] = field(default_factory=list)
    def write(self, entry: str) -> None:
        self.entries.append(entry)

def greet_logged(
    name: str,
) -> Depend[Need[Console] | Need[Log], None]:
    yield from greet(name)
    log = yield from need(Log)
    log.write(f"greeted {name}")

def greet_all(
    names: list[str],
) -> Depend[Need[Console] | Need[Log], None]:
    for name in names:
        yield from greet_logged(name)

if __name__ == "__main__":
    log = Log()
    run(supply(Console(), log)(greet_all)(["Alice", "Bob"]))
    print(log.entries)
#: Hello, Alice!
#: Hello, Bob!
#: ['greeted Alice', 'greeted Bob']
```

The new Effect is the `Log` write inside `greet_logged()`.
Every function on the path to it gains a `Need[Log]`,
here `greet_logged()` and its caller `greet_all()`,
while `greet()` keeps its signature.

Stateless still requires those edits.
The type checker names each place that needs changing,
and the check passes once you fix the last one.
To see that, delete `| Need[Log]` from either annotation.
If you remove it from `greet_all()`,
`ty` reports an `invalid-yield` at `yield from greet_logged(name)`,
since the `yield from` relays a `Need[Log]` and the signature now declares `Need[Console]` alone.

The type checker covers dependencies passed as parameters too.
If you forget the new argument at a call, `ty` reports a `missing-argument`.
The difference is how many places you edit.
A new parameter changes every call site along with every signature,
and each function in between accepts the object and hands it onward.
A new Ability changes the signatures and the `supply()` call at the edge.
`yield from greet_logged(name)` stays as it is.
The instance appears once, at `supply()`.

Multiple Abilities combine with `|` because the union describes one request at a time.
Each request `greet_all()` yields is either a `Need[Console]` or a `Need[Log]`.
Over the whole run, `greet_all()` makes both kinds of request,
so `supply()` must provide a `Console` and a `Log`.

`supply()` can also provide them one layer at a time.
`supply(Log())(greet_all)` has the type `(list[str]) -> Depend[Need[Console], None]`,
and wrapping that in `supply(Console())` leaves `(list[str]) -> Success[None]`.
You can bind some Abilities near the Effect and the others at the edge.
After each layer, the type lists the Abilities still to supply.

A `type` alias normally shortens a repeated union such as `Need[Console] | Need[Log]`.
Elsewhere the book writes such an alias.
`ty` 1.4.0 reports an `invalid-yield` for an undeclared Ability when the return annotation is an alias such as `type Greeting = Depend[...]`,
as it does for the written-out signature of `greet_all()`.
This book still writes out Effect signatures in full,
because the union is the information.
Every Ability and failure a function declares stays visible at the point of use.
Before you shorten a signature with an alias,
confirm that your type checker reports an undeclared Ability in a function annotated with the alias.

Without the annotation, `ty` stops checking the requests.
`ty` 1.4.0 infers no return type for an unannotated generator function.
If you delete `greet_all()`'s return annotation,
`supply(Log())(greet_all)` has the type `Unknown`,
and `ty` accepts a `run()` of it with the `Need[Console]` unsupplied.
The program then raises a `MissingAbilityError` at runtime.
Pyright infers the union from the `yield from` and reports the `run()` call.

## A Missing `yield from`

Calling an effectful function builds a description.
The description runs when a `yield from` delegates to it.
In `greet_all.py`, the `yield from` inside `greet_all()` relays `greet(name)`'s request to the driver.
If you write that loop body as a bare `greet(name)`,
`ty` reports an `invalid-implicit-return`:
"Function always implicitly returns `None`."
That diagnostic looks like protection, but it is an accident.
That `yield from` is the only `yield` in `greet_all()`,
so deleting it turns `greet_all()` into an ordinary function.
The diagnostic is about the `None` that an ordinary function returns,
not about the discarded Effect.

A function with a second `yield` stays a generator function after the deletion.
`greet_logged()` in `audit_log.py` makes two requests,
one for the greeting and one for the log.
If you write its first line as a bare `greet(name)`, every check passes.
In that version, the type checker and `ruff` accept the code, the program runs,
the log gains both entries, and no greeting prints.
The `greet(name)` call still builds a description,
and the body discards it unrun.

ZIO allows the same mistake for the same reason.
An Effect written as a bare statement is a discarded value there too.
In ZIO Direct the fix is `.run`,
and in a `for` comprehension it is the `<-` binding.
In Python it is `yield from`.
The description/execution split causes the hazard, not generators.
When an Effect appears to do nothing, look for a missing `yield from`.

## One Effect, Many Environments

`audit_log.py` supplies two Abilities at one call site.
A test suite usually needs many such call sites, one per environment.
`holds()` has two dependencies, a `Material` and a `Nailer`,
and reports whether the material withstands the nailer's force:

```python
# nailer.py
from record import record
from stateless import Depend, Need, need

@record
class Material:
    strength: int

@record
class Nailer:
    force: int

def holds() -> Depend[Need[Material] | Need[Nailer], bool]:
    material = yield from need(Material)
    nailer = yield from need(Nailer)
    return nailer.force < material.strength
```

`Material` and `Nailer` are distinct types,
so `supply()` matches each request to one of them.
Because `holds()` declares its dependencies in its return type rather than its parameter list,
varying the environment means varying data.
Each row of the test's table is one environment:

```python
# test_nailer.py
from typing import Final
import pytest
from nailer import Material, Nailer, holds
from stateless import run, supply

WOOD: Final[Material] = Material(strength=5)
PLASTIC: Final[Material] = Material(strength=10)
HAND: Final[Nailer] = Nailer(force=4)
ROBOTIC: Final[Nailer] = Nailer(force=11)

@pytest.mark.parametrize("material, nailer, expected", [
    (WOOD, HAND, True),
    (PLASTIC, HAND, True),
    (WOOD, ROBOTIC, False),
    (PLASTIC, ROBOTIC, False),
])
def test_holds(
    material: Material, nailer: Nailer, expected: bool
) -> None:
    assert run(
        supply(material, nailer)(holds)()) is expected
```

One test function covers four environments.
A new `Material` adds one row for each nailer.

Dependencies as parameters serve this test equally well,
because `holds(material, nailer)` is easy to call four times.
The two styles differ when a function three calls deep requests the dependency.
The parameter version then adds two parameters to every function on the path.
This version changes the table row alone.
The call chain in `audit_log.py` is that deep.
The test calls `greet_all()`, `greet_all()` calls `greet_logged()`,
and `greet_logged()` requests `Need[Log]` and calls `greet()`,
which requests `Need[Console]`.
Varying the environment there again changes the table row alone:

```python
# test_audit_log.py
import pytest
from audit_log import Log, greet_all
from greeter import Console
from recorder import Recorder
from stateless import as_type, run, supply

@pytest.mark.parametrize("console", [
    Console(), as_type(Console)(Recorder())])
def test_greet_all(console: Console) -> None:
    log = Log()
    run(supply(console, log)(greet_all)(["Alice"]))
    assert log.entries == ["greeted Alice"]
```

`greet_all()` and `greet_logged()` keep their parameter lists.
The parameter version adds a `console` parameter to both, although `greet()`,
one level further down, is the one function that uses it.

## Built-in Dependencies {#builtin-dependencies}

Stateless provides three dependencies,
one of them named `Console` like the class in `greeter.py`:

- `Console` in `stateless.console`,
  whose `print_line()` and `read_line()` *accessors* call its `print()` and `input()` methods
  (an accessor is a small function that wraps one request and declares its answer type)
- `Files` in `stateless.files`, which reads a whole file
- `Time` in `stateless.time`, a clock whose one method is `sleep()`

Before you write a dependency class of your own,
check what the library provides.

All three are concrete classes rather than interfaces.
A test double for one of them must therefore inherit from it,
as `Recorder` inherits from `greeter.py`'s `Console`.

## Supplying an Interface

[Swapping the Implementation](#swapping-the-implementation)
substitutes a `Recorder` for a `Console` through `as_type(Console)`.
The substitution must satisfy two checks,
one by the type checker and one at runtime.

### What the Type Checker Reads

`supply()` reads the Ability from the static type of its argument.
`supply(recorder)` therefore builds a handler for `Need[Recorder]`,
a different Ability from the `Need[Console]` that `greet()` requests.
`as_type(Console)(recorder)` converts the argument's static type into `Console`,
so `supply()` builds a `Need[Console]` handler.

At runtime `as_type(Console)` returns an identity function,
which hands back the object it receives.
Only the static type changes.

`typing.cast(Console, recorder)` produces the same static type as `as_type(Console)(recorder)`,
but the type checker checks the two calls differently.
`cast()` is an unchecked assertion.
The type checker accepts it for an object of any type.
`as_type(Console)` returns a function annotated `(Console) -> Console`,
so the type checker verifies that the object it receives is a `Console`.
`as_type()` widens to a supertype.
`cast()` replaces one type with any other.

### What `isinstance()` Checks

`supply()` builds a handler that checks each request with `isinstance(instance, ability.t)`,
where `ability.t` is the class inside the `Need`.
In `test_greeter.py`, `ability.t` is `Console` and `instance` is `recorder`.
`isinstance(recorder, Console)` succeeds because `Recorder` inherits from `Console`.
So two separate things make that test work:
`as_type(Console)` satisfies the type checker,
and the inheritance satisfies the runtime check.

Through the inheritance,
`Recorder` also receives every method `Console` gains later.
`Recorder` overrides everything it inherits from `Console`,
so today the inheritance has one consequence:
a `Recorder` counts as a `Console`, for the type checker and for `isinstance()`.
If you add a `read_line()` method to `Console` tomorrow,
`Recorder` inherits the real one,
so a test meant to record performs live console I/O.
No check reports the live I/O.

### An Interface Instead of a Base Class

Stateless's own [`Console`](#builtin-dependencies) is a concrete class.
Only a subclass can replace it.
Its accessors request that class with `need(Console)`,
so `isinstance()` accepts an instance of the class or a subclass.
A structurally identical double fails twice.
The type checker rejects the `as_type(Console)` call,
because it compares a concrete class by name.
If a `cast()` asserts the static type,
the run fails with a `MissingAbilityError`.

The built-in `Console` implements `input()` as well as `print()`,
so a double that overrides `print()` and inherits `input()` reads live stdin.
An interface has no implementation to inherit by accident:

```python
# console_protocol.py
from typing import Protocol, runtime_checkable
from stateless import Depend, Need, need

@runtime_checkable
class Console(Protocol):
    def print(self, message: str) -> None: ...

class Terminal:
    def print(self, message: str) -> None:
        print(message)

def greet(name: str) -> Depend[Need[Console], None]:
    console = yield from need(Console)
    console.print(f"Hello, {name}!")
```

A full EMS [separates each Effect's interface from its implementation](44_Effects--Effect_Management.md#tracking-and-management).
`Console` as a `Protocol` is the interface.
`Terminal` is one implementation and `Recorder` is another.
`greet()` refers to neither.
An implementation qualifies as a `Console` without inheriting from it,
because a `Protocol` matches on structure.

`supply()` matches requests with `isinstance()`.
`isinstance()` accepts a `Protocol` marked `@runtime_checkable` and raises a `TypeError` on any other,
so the Protocol carries that decorator.

You still need `as_type()`.
Here, `supply()` receives a `Terminal` both ways, bare and through `as_type()`:

```python
# protocol_supply.py
from console_protocol import Console, Terminal, greet
from stateless import as_type, run, supply

run(supply(Terminal())(greet)("Alice"))  # type: ignore
#: Hello, Alice!
run(supply(as_type(Console)(Terminal()))(greet)("Bob"))
#: Hello, Bob!
```

Both lines print, because `isinstance()` accepts a `Terminal` as a `Console` by structure.
If you remove the `# type: ignore`, `ty` rejects the first one:

```text
error[invalid-argument-type]: Argument to function `run` is incorrect
 --> protocol_supply.py:5:5
  |
5 | run(supply(Terminal())(greet)("Alice"))
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^ Expected
  |     `Generator[Async | Exception, Any, Unknown]`, found
  |     `Generator[Need[Console], Any, None]`
```

`Terminal` satisfies `Console` by structure,
for the type checker as for `isinstance()`.
The bare `supply(Terminal())` line fails the type check because `supply()` builds its handler from the static type of its argument.
That handler answers `Need[Terminal]` and leaves `greet()`'s `Need[Console]` in place.
The unhandled request stays in the type of the Effect that `run()` receives,
so the type checker reports the `run()` call.

An interface needs the `as_type()` upcast for every object you supply.
You can instantiate a concrete `Console` and supply it with no upcast,
but you cannot instantiate a `Protocol`,
so each object has an implementation's static type.

`console_protocol.py` is the form to write in production.
Where this chapter's listings need a `Console`, most use a concrete class,
because an interface adds an `as_type()` call wherever a listing passes an implementation directly to `supply()`.
[Composing a Program](47_Effects--Stateless_in_Practice.md#composing-a-program)
declares its dependencies as `Protocol`s and shows the annotation that replaces that call.

Write one boundary function whose parameter annotations specify the interface types,
and call `supply()` inside it.
The parameter annotation upcasts the argument,
so every call site passes its implementation bare.
The functions between that boundary and the Effect keep the same signatures whether the Ability is a `Protocol` or a concrete class.
An annotated local variable is different.
`screen: Console = Terminal()` narrows back to `Terminal` at the assignment,
so `supply(screen)` builds a `Need[Terminal]` handler again.

## When Two Implementations Match

`isinstance()` checks a `Protocol` by method names alone,
so it accepts every supplied object that defines `print()`.
If you supply two of them, argument order decides which one answers the request:

```python
# ambiguous_supply.py
from dataclasses import dataclass, field
from console_protocol import Console, Terminal, greet
from stateless import as_type, run, supply

@dataclass
class Capture:
    messages: list[str] = field(default_factory=list)
    def print(self, message: str) -> None:
        self.messages.append(message)

screen = as_type(Console)(Terminal())
capture = Capture()
memory = as_type(Console)(capture)
run(supply(screen, memory)(greet)("Alice"))
#: Hello, Alice!
print(capture.messages)
#: []
run(supply(memory, screen)(greet)("Bob"))
print(capture.messages)
#: ['Hello, Bob!']
```

`Terminal` and `Capture` share no base class, and neither names the other.
Both satisfy `Console` structurally, so `isinstance()` accepts either.
The handler answers the request with the first instance that `isinstance()` accepts.
`greet()`'s body is the same in both runs.
The type checker accepts both runs alike,
because both bindings have the same type.
The listing upcasts both instances with `as_type(Console)`,
because each one's static type is its own class, `Terminal` or `Capture`.

Here Stateless lacks a check that ZIO performs.
ZIO reports two implementations of one requirement as a compile-time error naming both candidates,
because its `provide` resolves the dependency graph during compilation.
`supply()` resolves each request at runtime by scanning its arguments.
It accepts two implementations of one Ability and answers each request with the implementation that comes first in the argument list.
Give Abilities distinct method names when that ambiguity is possible,
and supply one implementation per Ability.

## Layering Handlers

Two instances in one `supply()` call take precedence in argument order.
Two `supply()` calls have an order of their own.
A handler answers each request that matches one of its instances and re-yields every other request to the next handler out.
A second `supply()` wrapped around the first answers the requests the inner one re-yields.
`answering_proxy.py` in [Generators](45_Effects--Generators.md#a-generator-in-the-middle)
shows that mechanism written out as a generator function:
`proxy()` answers the questions in its table and yields the rest up to `drive()`.

A dependency injection container often lets you register a fallback for a type that no other registration provides.
Stateless has no such registration, and `need()` takes no default argument.
Layering handlers produces the fallback.
Here, `Console` carries a tag so the output says which handler answered:

```python
# default_console.py
from record import record
from stateless import Depend, Need, need, run, supply

@record
class Console:
    tag: str
    def print(self, message: str) -> None:
        print(f"[{self.tag}] {message}")

def greet(name: str) -> Depend[Need[Console], None]:
    console = yield from need(Console)
    console.print(f"Hello, {name}!")

fallback = supply(Console("default"))
run(fallback(greet)("Alice"))
#: [default] Hello, Alice!
chosen = supply(Console("chosen"))(greet)
run(fallback(chosen)("Bob"))
#: [chosen] Hello, Bob!
```

`fallback` is an ordinary handler, applied at the edge.
The second run first wraps `greet()` in an inner `supply()`,
which answers the `Need[Console]` request before the request reaches `fallback`.
The handler nearest the Effect answers first,
and the outer one handles the requests that remain.
The type records which handler answered.
`chosen` is already `(str) -> Success[None]`,
so `fallback(chosen)` keeps that type.

A function declares its `Need` so the type checker reports a missing binding.
A default removes that check.
An Effect missing its `Console` now passes the type check and runs.
A forgotten binding then appears as the default `Console`'s output rather than as an error.
Use a fallback for a genuine default, a null logger or a no-op console,
not to silence a type error that reports a missing binding.

## Dependency Injection

Dependency injection (DI) has one goal:
separate a function from the choice of what it uses.
A function that constructs its own `Console` always uses that class.
A function handed a `Console` can receive a recorder in a test,
a terminal in production, and a scripted one in a demo.

Conventional DI meets that goal with a container.
The container maps each type to the instance that satisfies it,
and hands out those instances during execution.
The simplest container is a service locator,
where a function body asks the container for what it needs:

```python
# dependency_injection.py
from typing import Any, Final
from exceptions import expect
from greeter import Console

class NotRegistered(Exception):
    pass

DI_CONTAINER: Final[dict[type, Any]] = {}

def register[T](t: type[T], instance: T) -> None:
    DI_CONTAINER[t] = instance

def get[T](t: type[T]) -> T:
    try:
        return DI_CONTAINER[t]
    except KeyError as e:
        raise NotRegistered(t.__name__) from e

def greet(name: str) -> None:
    console: Console = get(Console)
    console.print(f"Hello, {name}!")

expect(NotRegistered, greet, "Alice")  # [1]
#: [NotRegistered] Console
register(Console, Console())
greet("Alice")  # [2]
#: Hello, Alice!
```

The type is the registration key.
A dictionary matches the key exactly,
so `get(Console)` never returns an instance registered under a subclass of `Console`.
By contrast, `supply()` takes bare instances and matches a request with `isinstance()`,
so two instances that satisfy one `Need` are [ambiguous](#when-two-implementations-match).

The DI registration key matches lookups and sets the type for which an instance answers.
A call such as `register(Console, Recorder())` binds an implementation to the type the caller requests,
as `as_type(Console)` does for `supply()`.
`supply()` [reads each Ability from its argument's static type](#supplying-an-interface),
so to the type checker `supply(recorder)` is a `Handler[Need[Recorder]]`,
which leaves `greet()`'s `Need[Console]` in place.

`DI_CONTAINER` holds instances of unrelated types.
A `dict` gives every value the same type.
With `object` as the value type,
the type checker rejects `get()`'s `return DI_CONTAINER[t]`,
because an `object` is not a `T`.
`Any` passes as a `T`, so the values are `Any`.
`register()`'s signature therefore states the invariant that the container's type cannot express:
the value under key `type[T]` is a `T`.
The type checker does not enforce that invariant.
It accepts a call such as `register(Console, 42)`, because with `T` as `object`,
both arguments fit the signature.

`greet()`'s body matches `greeter.py`'s `greet()` line for line,
apart from `console: Console = get(Console)` in place of `console = yield from need(Console)`.
Its signature matches the signature of `plain_greet()` in [Declaring a Dependency](#declaring-a-dependency).
Both read `(str) -> None`, and neither shows where the output goes.

The `greet("Alice")` call at `[1]` fails at runtime because it runs before `register()` binds a `Console`.
The second, at `[2]`, succeeds because the binding now exists.
The two calls are identical.
No type records whether `register()` has run, so the type checker accepts both.

The service locator meets DI's goal.
The `Console` is swappable.
But the service locator relocates a [side cause](44_Effects--Effect_Management.md#what-is-an-effect)
rather than declaring one, so the type checker does not validate the dependency.

Constructor injection is the stronger, more common form of DI,
and frameworks such as FastAPI's `Depends` use it.
Constructor injection answers the complaint that the type checker does not validate the dependency.
The dependency arrives as a parameter,
so a static type checker validates every call that supplies one.
You bind the dependency once, at the endpoint or the constructor.
Every function called from there passes the dependency onward as a parameter.
An EMS replaces that parameter with an Ability in the return type.

An EMS requires more than the service locator does.
The dependency must appear in the signature so the type checker can verify the dependency.
That is why the EMS `greet()` returns `Depend[Need[Console], None]` while `dependency_injection.py`'s `greet()` returns `None`.
An EMS tracks every dependency,
so the type checker reports errors that a programmer's memory or an exhaustive test suite must otherwise find.

### No Container, Three Consequences

Stateless has no container.
`supply()` is a function call, and its arguments are the bindings.
Three consequences follow:

1. Stateless checks come before the program runs.
   A DI container reports a missing registration at the moment a lookup runs,
   at startup or much later, on an untested path.
   If you remove the `# type: ignore` from `unsupplied.py`,
   the type checker reports the [unsupplied `Need[Console]`](#forgetting-to-supply).

2. Stateless bindings are per call rather than per process.
   DI usually holds one binding per type for the life of the program.
   Each `supply()` call binds its instances for the function it wraps,
   so two bindings for the same type can be live at once.
   The screen and memory `Console`s in [When Two Implementations Match](#when-two-implementations-match)
   are two such bindings.
   Each test case supplies its own bindings and starts clean.
   A typical DI container has one flat registry and no equivalent to [handler layering](#layering-handlers).

3. Stateless Abilities appear in the function's type.
   A service locator leaves that information in the function bodies.
   You must read the implementation to learn what a function that calls `get()` needs.
   `holds()` declares `Need[Material] | Need[Nailer]` in its signature.
   A caller that does not supply them inherits both Abilities.

### Churn in Every Signature

An Ability that every caller inherits is also a drawback.
When you [add an Ability](#retrofitting-an-effect)
such as `Need[Log]` to a working function, its return type changes,
and so does the return type of every function between it and the `supply()` call.
With a service locator, the same change leaves every signature as it was.

Type checking is the earliest practical time to discover a forgotten dependency,
so the drawback concerns churn and coupling rather than correctness.
A pass-through function such as `greet_all()` still declares `Need[Log]` in its type.
Removing that Ability later changes every signature on the path a second time.
People complained of the same churn in [Java's checked exceptions](44_Effects--Effect_Management.md#catch-the-exception-you-expect),
where an exception added three levels down meant editing every signature above it.
That complaint is the reason [Effects Propagate](#effects-propagate)
compares the propagation to `async`.

## Waiting on a Coroutine

`Async` is the one Ability that `run()` answers on its own,
which is why [the type `run()` expects](#forgetting-to-supply) includes it.
`wait()` makes an `Async` request,
so a function that calls it declares `Async` in its signature.
`wait()` accepts any awaitable,
and `yield from wait(...)` evaluates to that awaitable's result:

```python
# stateless_coroutine.py
import asyncio
from stateless import Async, Depend, run, wait

async def fetch(url: str) -> str:
    await asyncio.sleep(0.01)
    return f"fetched {url}"

def report(url: str) -> Depend[Async, str]:
    body = yield from wait(fetch(url))
    return f"{body = }"

if __name__ == "__main__":
    print(run(report("http://example.com")))
#: body = 'fetched http://example.com'
```

Every `Depend` signature so far reads `Depend[Need[...], ...]`,
while this one writes the Ability bare.
One rule covers both cases: the first parameter of `Depend` holds Abilities.
`Async` is an Ability, so the signature writes it bare.
`Console` is an ordinary class,
and `Need[Console]` is the Ability that asks for it.
The first type parameter's bound is `Ability`,
so the type checker rejects `Depend[Console, None]` at the annotation.
[Abilities Are Not Special](47_Effects--Stateless_in_Practice.md#abilities-are-not-special)
defines a custom Ability and explains what that type bound rejects.

An `Async` request carries an awaitable and asks the driver to await it.
`run()` does that with the event loop it starts.
So the driver, rather than a `supply()`, answers `Async`.
`supply()` answers `Need` requests and passes every other Ability outward.

`report()` is not an `async def` and contains no `await`,
yet its result comes from a coroutine.
`wait()` yields the coroutine as a request, and the driver awaits it.
Because the driver does the awaiting,
neither `report()` nor anything that calls it needs `async`.

### `sleep()` Carries Two Abilities

You need `wait()` at the point where an Effect requests a coroutine's result.
For a function that already returns an Effect, `yield from` is enough,
because `yield from` composes the returned Effect into the caller's Effect.
`stateless.time.sleep()` is such a function, and it declares two Abilities,
`Need[Time]` and `Async`.
Here, `delayed_sum()` composes `sleep()` with a bare `yield from`:

```python
# sleep_effect.py
from stateless import Async, Depend, Need
from stateless.time import Time, sleep

def delayed_sum(
    values: list[int],
) -> Depend[Need[Time] | Async, int]:
    total = 0
    for value in values:
        yield from sleep(0.01)
        total += value
    return total
```

`sleep()` returns `Depend[Need[Time] | Async, None]`,
so `delayed_sum()` inherits both Abilities.

With the library's own `Time` supplied,
each `sleep(0.01)` waits the full interval:

```python
# real_clock.py
import time
from sleep_effect import delayed_sum
from stateless import run, supply
from stateless.time import Time

start = time.perf_counter()
result = run(supply(Time())(delayed_sum)([1, 2, 3]))
elapsed = time.perf_counter() - start
print(result)
#: 6
print(f"{elapsed >= 0.03 = }")
#: elapsed >= 0.03 = True
```

The Stateless `sleep()` makes two requests,
`need(Time)` for the clock and `wait()` for the await:

```python
def sleep(
    seconds: float
) -> Depend[Need[Time] | Async, None]:
    time = yield from need(Time)
    yield from wait(time.sleep(seconds))
```

The local `time` is the supplied `Time` instance,
not the standard library's `time` module,
so `time.sleep(seconds)` is the coroutine that `Time.sleep()` returns.
`Time.sleep()` is the only `async def` here.
`wait()` hands its coroutine to the driver, which awaits it,
so `delayed_sum()` stays an ordinary generator function.

`Time` has no special status in Stateless.
It is an ordinary class whose one method is `async def sleep()`.
`supply(Time())` binds an instance the way `supply(Console())` does.

### A Clock That Never Waits

Reading a clock is a [side cause](44_Effects--Effect_Management.md#what-is-an-effect).
`Need[Time]` moves that side cause into the Ability channel.
A test then supplies a clock that never waits:

```python
# test_instant_clock.py
from dataclasses import field
from typing import override
from record import record
from sleep_effect import delayed_sum
from stateless import as_type, run, supply
from stateless.time import Time

@record(slots=False)
class Instant(Time):
    waited: list[float] = field(default_factory=list)
    @override
    async def sleep(self, seconds: float) -> None:
        self.waited.append(seconds)

def test_clock_never_waits() -> None:
    clock = Instant()
    supplied = supply(as_type(Time)(clock))
    assert run(supplied(delayed_sum)([1, 2, 3])) == 6
    assert clock.waited == [0.01, 0.01, 0.01]
```

The same three sleeps take at least 30 milliseconds in `real_clock.py`.
Here `Instant.sleep()` records each interval and returns immediately.

`delayed_sum()` runs the same body with either clock.
The test upcasts `clock` with [`as_type(Time)`](#supplying-an-interface),
as `test_greeter.py` upcasts `recorder` with `as_type(Console)`.

`Instant` is a record because `Time` is a frozen data class,
and a data class that inherits from a frozen one must be frozen too.
`Instant` is `@record(slots=False)` because `Time` declares no `__slots__`.
Freezing prevents rebinding `waited`.
`sleep()` can still append to the list that `waited` holds.

## Where to Call `run()`

`run()` starts an event loop and drives the Effect inside it.
Its body is `return asyncio.run(run_async(effect))`.
[Building and tearing down that loop](47_Effects--Stateless_in_Practice.md#run-builds-a-loop-per-call)
takes time, even for an Effect with no `Async` in it.
On Windows, `run(success(42))` measured about 320 microseconds,
more than four orders of magnitude above a plain function call.
On Linux it measured about 35 microseconds.
Each `run()` call takes that time, so you call `run()` once,
at the outermost edge of a program.
`test_nailer.py` starts an event loop once per parametrized case,
which is fine for four rows and adds up over a much longer parametrized list.

The event loop has a second consequence when you incorporate Stateless into an existing application.
`asyncio.run()` cannot start a second event loop inside a running one,
so you cannot call `run()` from any `async def`:

```python
# inside_a_loop.py
import asyncio
from exceptions import expect
from greeter import Console, greet
from stateless import run, run_async, supply

bound = supply(Console())(greet)

async def main() -> None:
    expect(RuntimeError, run, bound("Alice"))
    await run_async(bound("Bob"))

asyncio.run(main())
#: [RuntimeError] asyncio.run() cannot be called from a
#: running event loop
#: Hello, Bob!
```

`run()` builds the `run_async()` coroutine and hands it to `asyncio.run()`,
which raises a `RuntimeError` because an event loop is running.
Nothing awaits the coroutine,
so the program also prints a `RuntimeWarning` to standard error.
The output above shows standard output alone, so it leaves out the warning.
The warning is harmless, and a reliable sign of this mistake.
It appears whenever asynchronous code calls `run()`.

`run_async()` is the driver that `run()` uses, written as a coroutine,
so you `await` it.
A synchronous program calls `run()` once at its outermost edge.
An asynchronous program such as a web service or a bot awaits `run_async()` at the edge of each request.

Calling `run()` inside a coroutine is a runtime error rather than a type error.
Whether an event loop is running is a fact about the moment of the call,
not about any type.
For the opposite mistake,
calling `run_async()` without `await` in synchronous code,
`ty` reports an `unused-coroutine` warning.

## An Effect Runs Once

A description you can hold as a value looks like one you can run twice.
In Stateless that description runs once, because it is a generator,
and one `run()` exhausts a generator:

```python
# effect_runs_once.py
from greeter import Console, greet
from stateless import run, success, supply

bound = supply(Console())(greet)
description = bound("Alice")
run(description)  # [1]
#: Hello, Alice!
print(repr(run(description)))  # [2]
#: None
run(bound("Bob"))
#: Hello, Bob!
constant = success(42)
print(run(constant), run(constant))
#: 42 42
```

The `run()` at `[1]` exhausts the generator.
The `run()` at `[2]` drives that exhausted generator and gets an immediate `StopIteration` whose value is `None`.
Calling `bound("Bob")` builds a fresh description, and that one runs.
A second call to `bound("Alice")` builds a fresh one too.

An Effect from `success()` can run more than once,
because `success()` returns a `SuccessEffect` instead of a generator object.
A `SuccessEffect`'s `send()` raises `StopIteration` carrying the value on every call,
so every `run()` of that Effect returns the value.

Here Stateless differs from Effect systems in other languages.
A ZIO or Effect-TS value is an immutable description that you can interpret as often as you like,
so the combinators in those libraries are operations on that value.
In ZIO, `action repeat policy` repeats the Effect that `action` describes.
Stateless has `repeat()` and `retry()` too,
but each takes a schedule and returns a decorator of type `Callable[P, Effect[...]] -> Callable[P, Effect[...]]`.
They decorate the function,
because the function can produce a second description.
`supply()` returns a decorator over functions for the same reason,
and so do `throws()` and `catch()` in [The Error Channel](#the-error-channel).

<!-- The "---" below is the author's own em-dash. Leave it. House.EmDash
     exists to catch em-dashes the author did not write. -->
<!-- vale House.EmDash = NO -->
So pass the function rather than the Effect.
A Stateless Effect runs once: build it, run it, discard it.
Storing one in a registry to run later, handing the same one to two consumers,
or keeping one around to retry after a failure---each of these returns `None` on the second run instead of raising an exception.
Other Effect systems let you describe the work once and decide later how many times to perform it.
In Stateless, that decision belongs to whoever still holds the function.
<!-- vale House.EmDash = YES -->

[`memoize()`](47_Effects--Stateless_in_Practice.md#repeat-and-memoize)
is the one decorator that gives a second `run()` a result,
and it caches the result rather than running the Effect a second time.
It wraps the Effect in an object that records the result and hands back that same result on a second `run()`.
Like `repeat()` and `retry()`, `memoize()` decorates the function.

## The Error Channel

The Ability channel is one half of an Effect's yield channel.
The other half is the error channel.

### Declaring a Failure with `@throws`

`@throws` converts a raised exception into a yielded one:

```python
# scores.py
from typing import Final, reveal_type
from stateless import throws

SCORES: Final[dict[str, int]] = {"Alice": 42, "Bob": 7}

@throws(KeyError)
def score(name: str) -> int:
    return SCORES[name]

if __name__ == "__main__":
    reveal_type(score)
```

`score()` looks like an ordinary function that raises a `KeyError`,
but `@throws` changes its type, as `ty check scores.py` shows:

```text
info[revealed-type]: Revealed type
  --> scores.py:12:17
   |
12 |     reveal_type(score)
   |                 ^^^^^ `(name: str) ->
   |                       Generator[KeyError, Any, int]`
```

The revealed type is `Try[KeyError, int]` with [the alias](#the-effect-type)
expanded.
The `Generator`'s first parameter carries [`A | E`](#the-effect-definition).
`Try` writes its `E` there and puts `Never` in `A`'s place,
so that parameter is `KeyError`.

Like the [`Result` type](42_Functional--Error_Handling.md#a-result-type),
`Try` declares a function's failure in its return type.
The two differ in form.
A `Result` is a wrapper the function returns at once,
and the caller matches on it.
A `Try` is a description that a driver runs later,
and its failure is a yielded value rather than a returned one.
A `Result`-shaped value appears in Stateless only after [`stateless.catch()`](#turning-an-error-into-a-value),
and there it is the bare union `int | KeyError` rather than a wrapper object.

For `Result`, you either rewrite the body to return an `Ok` or an `Err`,
or wrap the function in [`@safe`](42_Functional--Error_Handling.md#turning-exceptions-into-results),
which turns every ordinary exception into an `Err`.
`@throws` likewise leaves the body alone,
but it specifies the exception types it lifts and puts them in the signature rather than in a returned wrapper.

### A Failure Travels as a Value

Calling `score()` defers the lookup and returns an Effect.
If you advance the Effect one step with `next()`,
`next()` returns the `KeyError` as a value instead of raising it:

```python
# error_is_yielded.py
from scores import score

effect = score("Carol")
print(repr(next(effect)))
#: KeyError('Carol')
```

The body raises the exception.
`@throws` wraps that body in an ordinary `try`/`except`.
The wrapper catches the `KeyError` and yields the exception object on the yield channel,
which also carries Ability requests.
That is why the `Effect` alias puts `A | E` in the `Generator`'s first parameter.
Requests and failures are both values a description yields to its driver.

### Errors Propagate

A failure propagates through `yield from` the way an Ability request does,
so the caller's `Effect` type declares it too:

```python
# announce.py
from greeter import Console
from scores import score
from stateless import Effect, Need, need

def announce(
    name: str
) -> Effect[Need[Console], KeyError, None]:
    value: int = yield from score(name)
    console = yield from need(Console)
    console.print(f"{name}: {value}")
```

If you change the annotation to `Depend[Need[Console], None]`,
whose error channel is empty,
`ty` reports an `invalid-yield` at the `yield from score(name)` line,
as it does for an undeclared Ability.
Every function on the path must declare the `KeyError`.

`announce()` declares an Ability and a failure together.
The library's `read_file()`, in `stateless.files`, does too.
`@throws(FileNotFoundError, PermissionError)` decorates a function that returns `Depend[Need[Files], str]`,
so `read_file()`'s type declares one Ability and two failures.

### Declaring Is Not Handling

Declaring a failure leaves handling it up to you.
`run()` accepts an Effect with a failure still in its error channel.
`run()` throws that failure back into the generator,
and the failure propagates out of `run()` as an ordinary exception:

```python
# error_escapes.py
from announce import announce
from exceptions import expect
from greeter import Console
from stateless import run, supply

expect(KeyError, run, supply(Console())(announce)("Carol"))
#: [KeyError] 'Carol'
```

The error channel records which failures can occur.
`@throws` lifts the exception types it specifies into the error channel.
An exception of any other type passes through the decorator as an ordinary raised exception.
The exception stays out of every signature,
so the type checker accepts the code that raises it.
An exception raised from a body without `@throws` stays outside the type the same way.
[Nothing stops an undeclared Effect](47_Effects--Stateless_in_Practice.md#nothing-stops-an-undeclared-effect)
examines that limit.

## Turning an Error Into a Value

Stateless handles a declared failure with `catch()`.
`catch()` empties the error channel the way `supply()` empties the Ability channel,
but the two do different things with what they remove.
`supply()` answers the Ability inside the Effect,
so [the Ability parameter becomes `Never`](#supplying-the-dependency),
while the result type stays as it was.
`catch()` takes out the exception that `@throws` puts into the error channel and returns it as a value in the result:

```python
# catch_score.py
from collections.abc import Callable
from typing import assert_never
from greeter import Console
from scores import score
from stateless import (Depend, Need, Success, catch,
                       need, run, supply)

def report(name: str) -> Depend[Need[Console], None]:
    value: int | KeyError = yield from (
        catch(KeyError)(score)(name))
    console = yield from need(Console)
    match value:
        case KeyError():
            console.print(f"{name}: unknown")
        case int():
            console.print(f"{name}: {value}")
        case _:
            assert_never(value)

reporter: Callable[[str], Success[None]] = supply(
    Console())(report)
run(reporter("Alice"))
#: Alice: 42
run(reporter("Carol"))
#: Carol: unknown
```

The signature for `score()` is `(str) -> Try[KeyError, int]`.
`catch(KeyError)(score)` changes it to `(str) -> Success[int | KeyError]`.
`catch()` removes the error from the error type parameter,
which becomes `Never`, and adds it to the result type parameter.
So `report()` handles the failure with a `match` rather than an `except`.

`Success` describes the Effect rather than the lookup.
The error channel is empty,
because `catch()` moves the `KeyError` into the result.
The Effect always produces a result: a score,
or a `KeyError` that reports the missing score.
A raised `KeyError` is a failure.
A returned `KeyError` is data.

With the error in the result,
a caller must narrow the value to an `int` before using it as a number.
If you drop the `match` and use `value` as a number,
the type checker reports an error:

```text
error[unsupported-operator]: Unsupported `+` operation
  --> catch_score.py:13:30
   |
13 |     console.print(f"{name}: {value + 1}")
   |                              -----^^^-
   |                              |       |
   |                              |       Has type `Literal[1]`
   |                              Has type `int | KeyError`
```

That rejection is the same guarantee the `Result` type gives in [Error Handling](42_Functional--Error_Handling.md#reaching-the-answer),
and `catch()` provides it for `score()` as written.

## Multiple Errors

`@throws` and `catch()` each accept more than one error type.
`SCORES` in `scores.py` stores its values as `int`s,
so looking up a name is the only step and `KeyError` is the only failure.
`RAW` stores each score as text, which `read_score()` converts with `int()`:

```python
# read_score.py
from typing import Final
from stateless import throws

RAW: Final[dict[str, str]] = {"Alice": "42", "Bob": "seven"}

@throws(KeyError, ValueError)
def read_score(name: str) -> int:
    text = RAW[name]  # KeyError
    return int(text)  # ValueError
```

The lookup raises a `KeyError` for an unknown name,
and the conversion raises a `ValueError` for text `int()` rejects,
like Bob's `"seven"`.

`@throws(KeyError, ValueError)` makes `read_score()`'s signature:

```python
(str) -> Try[KeyError | ValueError, int]
```

You can catch both errors or only one:

```python
# catch_subset.py
from typing import assert_never
from read_score import read_score
from stateless import Success, Try, catch

both = catch(KeyError, ValueError)(read_score)
one = catch(KeyError)(read_score)

def all_handled(name: str) -> Success[str]:
    value: int | KeyError | ValueError = yield from (
        both(name))
    match value:
        case KeyError():
            return f"{name}: unknown"
        case ValueError():
            return f"{name}: unreadable"
        case int():
            return f"{name}: {value}"
        case _:
            assert_never(value)

def one_unhandled(name: str) -> Try[ValueError, str]:
    value: int | KeyError = yield from one(name)
    match value:
        case KeyError():
            return f"{name}: unknown"
        case int():
            return f"{name}: {value}"
        case _:
            assert_never(value)
```

`both` is `(str) -> Success[int | KeyError | ValueError]`.
Every failure moves into the result, so the error channel is empty.
Each failure reaches the `match` in `all_handled()` as a value.

`one` is `(str) -> Try[ValueError, int | KeyError]`.
The caught error moves to the result,
while the uncaught one remains in the error channel.
`one_unhandled()` leaves `ValueError` in the error channel,
so its signature must declare that failure.
When `run()` drives `one_unhandled("Bob")`,
it receives that failure and raises it as an ordinary exception,
as in `error_escapes.py`.
Testing confirms each outcome:

```python
# test_catch_subset.py
import pytest
from catch_subset import all_handled, one_unhandled
from stateless import run

@pytest.mark.parametrize("name, expected", [
    ("Alice", "Alice: 42"),
    ("Bob", "Bob: unreadable"),
    ("Carol", "Carol: unknown"),
])
def test_all_handled(name: str, expected: str) -> None:
    assert run(all_handled(name)) == expected

def test_one_unhandled() -> None:
    assert run(one_unhandled("Alice")) == "Alice: 42"
    assert run(one_unhandled("Carol")) == "Carol: unknown"
    with pytest.raises(ValueError):
        run(one_unhandled("Bob"))
```

In `test_one_unhandled()`,
the exception that `run()` raises is the `ValueError` that `one_unhandled()`'s signature declares.
A failure leaves the error channel in one of two ways:
`catch()` moves it into the result, or `run()` raises it at the edge.

## Catching Is Not Handling

An ordinary `try`/`except` can also catch a declared failure.
It differs from `catch()` in what the signature then declares and in where it works.
`run()` throws a failure back into the generator,
so a `try`/`except` around a `yield from` catches it,
provided no handler and no `catch()` sits between `run()` and that generator.
The generator yields the exception as a value,
`run()` receives it and calls the generator's `throw()` method,
and `throw()` raises the exception at the [innermost suspended `yield`](45_Effects--Generators.md#throw-and-close-reach-the-innermost-generator).
That `yield` belongs to the Effect to which the `yield from` delegates.
The exception propagates out of that Effect as any raised exception does,
and the `except` clause around the `yield from` catches it.

Catching a failure with `except` is different from handling it.
The caught failure stays in the error channel,
so the signature keeps declaring a failure that can no longer escape.
Only `catch()` moves an error out of the error channel and into the result.
A `catch()` further out takes the failure before an inner `except` can catch it.
One listing shows an `except`, a `catch()`,
and a `catch()` wrapped around an `except`:

```python
# except_vs_catch.py
from typing import assert_never
from scores import score
from stateless import Success, Try, catch, run

def guarded(name: str) -> Try[KeyError, str]:
    try:
        value: int = yield from score(name)
    except KeyError:
        return f"{name}: unknown"
    return f"{name}: {value}"

def moved(name: str) -> Success[str]:
    value: int | KeyError = yield from (
        catch(KeyError)(score)(name))
    match value:
        case KeyError():
            return f"{name}: unknown"
        case int():
            return f"{name}: {value}"
        case _:
            assert_never(value)

if __name__ == "__main__":
    print(run(guarded("Carol")), run(moved("Carol")))
    print(repr(run(catch(KeyError)(guarded)("Carol"))))
#: Carol: unknown Carol: unknown
#: KeyError('Carol')
```

`run()` returns `Carol: unknown` from both `guarded()` and `moved()`.
The two differ in their types.
`guarded()` must keep declaring a `KeyError` that can no longer escape it,
while `moved()` is a `Success`.
Wrapping `guarded()` in a `catch()` makes its inner `except` dead code.
`catch()` matches the yielded value before the driver gets it.
It returns that value as the result and leaves `guarded()` suspended at its `yield from`.

`supply()` returns a [`Handler`](#supplying-the-dependency),
and that `Handler` sits between `run()` and the generator.
The `Handler`'s loop passes an error outward instead of throwing that error back into the Effect it wraps.
The driver's `throw()` therefore raises the error in the `Handler`'s own stack frame,
not in `guarded()`'s stack frame.
The error propagates out of `run()`, and the inner `except` never runs:

```python
# handler_blocks_except.py
from except_vs_catch import guarded
from exceptions import expect
from greeter import Console
from stateless import run, supply

expect(KeyError, run, supply(Console())(guarded)("Carol"))
#: [KeyError] 'Carol'
```

In `except_vs_catch.py`, this `guarded()` returned `Carol: unknown`.
It requests no `Console`, so the `supply(Console())` around it does one thing:
pass the `KeyError` outward.

`catch_score.py` in [Turning an Error Into a Value](#turning-an-error-into-a-value)
has the same shape: `supply()` wraps a function that `run()` drives.
Its `catch()` still works, because `catch()` matches the yielded value.
The `except` clause in `guarded()` relies on the driver to throw the error back in,
but the `Handler` that `supply()` puts between them passes the error outward.

A `catch()` that names a different error type passes the `KeyError` outward as the `Handler` does.
With `catch(ValueError)(guarded)`,
the driver's `throw()` raises the error in the stack frame of the `catch()` wrapper.
`guarded()` stays suspended at its `yield from`,
and the `KeyError` propagates out of `run()`.

## Emptying the Channels

A channel empties in one of three ways,
two of which have a vocabulary of their own:

1. A dependency is an object created elsewhere.
   `need()` records the request as a `Need` in the type,
   and `supply()` answers it with an instance.
2. A failure is an exception.
   `@throws` lifts it into the type, and `catch()` takes it back out as a value.
3. The driver answers `Async` on its own and throws `MissingAbilityError` into the Effect for every other Ability.
   `Async` sits in the same channel as a `Need`, and to answer it,
   `run()` awaits the request's awaitable in the event loop it starts.

The vocabularies differ, but the operation is the same:
`supply()` and `catch()` each subtract from the type.
`supply()` removes an Ability from the union,
and the Ability channel is `Never` once a handler answers the last Ability.
`catch()` removes an error and moves it into the result,
where a `match` must account for it.
An Effect with both channels emptied is a `Success`.

`run()` accepts more than a `Success`.
Its parameter is `Effect[Async, Exception, R]`,
so the Effect you pass to it can still declare `Async` or a failure.
The type checker and `run()` treat the two channels differently:

- In `unsupplied.py`, the type checker rejects a `run()` call whose Effect still declares a `Need`,
  before the program starts.
- In `error_escapes.py`,
  `run()` accepts an Effect that still declares a failure,
  then raises that failure at the edge.

The difference follows from what each channel holds.
An unbound dependency has no answer anywhere in the program,
so a driver that receives such a request has one response,
`MissingAbilityError`.
An unhandled failure has a clear meaning at the edge: raise the exception,
which Python does with or without the Effect type.
So the two channels guarantee different things.
You must resolve a dependency before anything runs,
while a declared failure stays in the type until you choose where to handle it.
The type checker compares both declarations with the type of each value the function yields.
Leaving out an Ability or a failure that a `yield from` relays is a type error.

Every Ability in this chapter comes from the library.
[Stateless in Practice](47_Effects--Stateless_in_Practice.md)
shows how to write Abilities of your own and the handlers that answer them.

## Exercises

Try each exercise before opening its [solution](../Solutions/46_Effects--Stateless/).

1.  Add a `read()` method to the `Console` protocol in `console_protocol.py` and write `ask_and_greet()`,
    an Effect that asks for a name and greets the result.
    Supply a scripted `Console` in a test and a real one in a demo,
    and confirm `ask_and_greet()` stays unchanged between them.
2.  Take `undeclared_need.py`, remove the `# type: ignore`,
    and run `ty check` on it.
    Fix the error in the annotation and leave the body as it is,
    then check what `greet_all()`'s callers must now declare.
3.  Apply `reveal_type()` to `catch(ValueError)(one_unhandled)` and run `ty check`.
    Explain why its result type differs from `all_handled()`'s result type,
    given that both have handled every error `read_score()` declares.
4.  Rewrite `audit_log.py` so `Log` is a `Protocol` rather than a concrete class,
    then write a test that supplies a recording `Log` and a recording `Console` at once and asserts on both.
5.  Add a `Metal` material to `test_nailer.py` with a strength that survives the robotic nailer,
    and add its two rows to the table.
    Then explain why the test function body stays the same.
6.  This one looks ahead to `handle()`,
    which [Abilities Are Not Special](47_Effects--Stateless_in_Practice.md#abilities-are-not-special)
    covers.
    `default_console.py` defaults by supplying an instance.
    Write the other kind of default, one that builds the type the request names.
    `handle()` reads its handler's parameter annotation to decide what it answers,
    so a function annotated `Need[Console]` and returning `ability.t()` hands back a default-constructed instance of the requested class.
    Run it against `greeter.py`'s `greet()`,
    whose `Console` constructs with no arguments,
    and confirm the greeting prints.
    Then define a second dependency class and request it too,
    and report which requests your handler answered at runtime and which ones the type checker believes it answered.
    Account for the difference,
    using `handle()`'s `t = get_origin(t) or t` as the evidence.
7.  Break `audit_log.py` by removing the `yield from` in front of `greet(name)` in `greet_logged()`.
    Run `ty check`, `ruff check`, and the script,
    and record what each reports and what the program prints.
    Explain where the greetings went and why no tool reports an error.
    Then restore that `yield from`,
    and instead remove the `yield from` in front of `need(Console)` in `greeter.py`'s `greet()`.
    This time the type checker produces two diagnostics.
    Explain what each one catches,
    and why the type checker reports a dropped request when the body uses its value,
    and accepts one that the body discards.
8.  Build a registry of Effects:
    a `dict[str, Success[None]]` that maps each of two names to `supply(Console())(greet)(name)`.
    Run every entry, then run every entry a second time,
    and record what prints on each pass.
    Change the values to functions that build the Effect when called,
    and run both passes again.
    Explain which of the two shapes `retry()` requires,
    and why it takes a schedule and returns a decorator of type `Callable[P, Effect[...]] -> Callable[P, Effect[...]]`,
    rather than being an operation on an Effect.
9.  Write `report_all()`,
    which calls `stateless_coroutine.py`'s `report()` for three URLs with `yield from` and returns the three results.
    Work out what `report_all()`'s annotation must be,
    and confirm it with the type checker.
    Then call it from inside an `async def`,
    once with `run()` and once with `await run_async()`,
    and record what each one does.
    Explain why the type checker accepts both.
10. `announce()` declares `Effect[Need[Console], KeyError, None]`.
    Give it a second failure:
    a helper that formats the score and raises a `ValueError` on a negative one,
    lifted with `@throws(ValueError)`.
    Follow the type checker until the program builds,
    add a negative score to `scores.py`'s `SCORES` so the new failure can occur,
    then run it on a name that produces each failure and on one that succeeds,
    and say where the program reported each failure.
    Then delete `ValueError` from `announce()`'s annotation and record what the type checker reports and at which line.
11. `ambiguous_supply.py` picks its `Console` by argument order.
    Add a third implementation and predict, before running it,
    which of the six orderings send Alice's greeting where.
    Then follow the advice in [When Two Implementations Match](#when-two-implementations-match):
    give the recording implementation a method name the screen one does not have,
    declare each as its own `Protocol`,
    and show that handing the wrong implementation to an Effect is now a type error rather than a silent choice.
    Two implementations sharing one method name stay ambiguous under both `Protocol`s,
    so say what the technique does and does not prevent.
