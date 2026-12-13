# Sandbox

Sandbox is a personal repository for experimental code, sample programs, and
prototypes written to try out ideas, explore technologies, and examine how
things work through implementation.

Over time, these activities have produced a collection of examples and
computational experiments spanning programming languages, computer science,
mathematics, and related computational disciplines.

## Contents

1. [Overview](#1-overview)
2. [Areas of Exploration](#2-areas-of-exploration)
3. [Repository Structure](#3-repository-structure)
4. [Cross-Language Exercises](#4-cross-language-exercises)
5. [Running and Exploring the Examples](#5-running-and-exploring-the-examples)
6. [Design Philosophy](#6-design-philosophy)
7. [Documentation and Contribution Policy](#7-documentation-and-contribution-policy)
8. [Primary Branch](#8-primary-branch)
9. [License](#9-license)

---

<a name="1-about"></a>

## 1. Overview

The repository provides a place to write and keep code for experimentation,
learning, and technical investigation. Individual examples arise from
practical interests and questions, such as how a language feature works,
how to use a library, how an algorithm can be implemented, or whether a
mathematical or technical expectation can be confirmed through computation.

The accumulation of these examples over time has resulted in a collection
covering a broad range of academic and technical subjects. The contents
reflect the interests and questions explored through implementation rather
than a predetermined research or development program.

Several kinds of investigation coexist here. Small programs illustrate a
particular language feature or algorithm. Related examples compare the same
problem across languages or technologies. More substantial computational
experiments define inputs, evaluate results against mathematical or technical
expectations, and document their limitations. The repository also retains older
implementations as records of the technologies and approaches explored at the
time.

These examples form an experimental workspace rather than a maintained product
or a collection of supported utilities.

## 2. Areas of Exploration

The following areas organize the accumulated contents of the repository by
subject rather than by implementation language. They describe the problems,
concepts, and methods explored through individual examples and experiments.
The directory indexes in Section 3 and the corresponding local READMEs provide
navigation to individual implementations. A single experiment may contribute
to more than one subject area.

### 2.1 Programming Languages

The programming examples examine how different languages represent values,
express control flow, define functions, and organize data. They illustrate type
systems, object models, recursion, iteration, collection processing, and
standard library facilities. Implementing the same tasks in different languages
makes it possible to compare their expressive features and implementation
idioms while holding the computational problem constant.

### 2.2 Algorithms and Data Structures

The algorithmic examples cover sorting, frequency counting, prime generation,
integer computation, and the representation of relationships in graphs. They
examine the distinction between finding a possible sequence of operations and
establishing that a result can be reached under specified constraints.
Graph-based experiments also investigate how the arrangement of connections and
changes to those connections affect structural properties.

### 2.3 Mathematics and Numerical Computing

Mathematical experiments cover integer and finite-field arithmetic, linear
algebra, numerical approximation, and the comparison of computational
formulations. They examine how mathematical properties are expressed through
algorithms and how alternative formulations affect computational cost,
numerical accuracy, and the conditions under which solutions can be obtained. A
central distinction is that between mathematical equivalence and numerical
agreement, together with the relationship between available observations and
the identifiability of unknown quantities.

### 2.4 Probability, Statistics and Data Analysis

Statistical examples address the representation and analysis of data,
stochastic processes, estimation, and the comparison of theoretical quantities
with simulated observations. They examine how dependence between variables,
temporal correlation, observation conditions, and model assumptions affect the
quantities that can be estimated. Statistical calculations and visualizations
support the interpretation of results within the limits of the data and models
used.

### 2.5 Machine Learning and Information Science

The examples cover learning algorithms, natural language processing,
representation, and the use of information in computational models. Experiments
examine how quantization, changes to model parameters, feature or vocabulary
selection, and the dependence between observations affect outputs or the
information that can be recovered. Quantum information examples investigate
relationships between state representations, operations, entropy, and
uncertainty. The scope of each experiment is defined by its model and
evaluation conditions.

### 2.6 Formal Methods and Mathematical Logic

Formal proof examples examine the distinction between checking particular cases
and establishing a general mathematical statement. They illustrate how proof
obligations, assumptions, dependencies between lemmas, and counterexamples
determine whether a conclusion follows from the stated premises. These examples
complement numerical verification by examining logical validity through formal
proof checking.

### 2.7 Systems Programming and Security

The systems examples examine processes, communication between programs,
operating system facilities, and interactions with system resources. Security
examples investigate the conditions under which authentication, authorization,
cryptographic format validation, and access restrictions are valid. They
illustrate the importance of checking the relationship between an operation,
its inputs, the identity performing it, and the resources or state it can
affect.

### 2.8 Web Technologies and Application Development

The application examples cover client-side and server-side programming, browser
interaction, request handling, routing, rendering, and application state.
Comparisons of web frameworks examine how responsibility is distributed between
the client, the server, and the execution environment. Historical and more
recent examples illustrate different approaches to application structure and
the evolution of development practices.

### 2.9 Software Engineering

Software engineering experiments examine implementation equivalence, validation
criteria, the reliability of multistage processes, and the boundaries between
components. They distinguish the correctness of a system from the ability of an
evaluation procedure to establish that correctness. Other examples investigate
how changes to dependencies, responsibilities, or interfaces affect the
behavior and maintainability of a system.

### 2.10 Databases and Data Engineering

Data-oriented examples examine data representation, import, serialization,
storage, retrieval, and integration with other systems. They cover relational
and nonrelational data stores as well as the transformation of data for
computation and analysis. The examples illustrate how data models, storage
structures, and interfaces determine what information can be retained,
retrieved, and processed.

### 2.11 Compilers and Language Interoperability

The examples examine how programs are represented at lower levels and how code
written in one language interacts with another execution environment.
Intermediate representations, native library calls, and language extensions
illustrate the relationship between a source language, its runtime, and
external functionality. Interoperability examples demonstrate how program
components can share capabilities across language boundaries.

### 2.12 Technical Documentation and Visualization

Examples of technical communication cover mathematical typesetting,
presentation documents, graph representation, and data visualization. They
examine how mathematical expressions, relationships, and quantitative results
can be represented in forms appropriate to their intended use. Visualization
complements computation by making structural and numerical properties easier to
inspect and interpret.

<a name="2-directory-structure"></a>

## 3. Repository Structure

The top-level implementation directories are organized by language, platform,
or technology. For each of these directories, the link in the table leads to
its README, which introduces the technology and indexes the contents of that
directory. The `doc` link leads to the directory containing repository-wide
policy and license documents. The subject areas in Section 2 explain the
technical scope of the repository.

| Directory | Description |
| --- | --- |
| [`actionscript`](actionscript/README.md) | ActionScript and Flash display examples, and Flash Builder and Flex projects. |
| [`bash`](bash/README.md) | Bash implementations of the shared programming and mathematics exercises. |
| [`c`](c/README.md) | Shared exercises, systems programming, sockets, native Ruby extensions, and security probes. |
| [`clojure`](clojure/README.md) | Clojure implementations of the shared programming and mathematics exercises. |
| [`coffeescript`](coffeescript/README.md) | CoffeeScript exercises, functions, browser scripting, and D3 examples with JavaScript counterparts. |
| [`cpp`](cpp/README.md) | C++ exercises, language features, sorting algorithms, and native Python and Ruby extensions. |
| [`crystal`](crystal/README.md) | Crystal implementations of the shared programming and mathematics exercises. |
| [`csharp`](csharp/README.md) | C# implementations of the shared programming and mathematics exercises. |
| [`dart`](dart/README.md) | Dart implementations of the shared programming and mathematics exercises. |
| [`dot`](dot/README.md) | A standalone Graphviz graph description. |
| [`elixir`](elixir/README.md) | Elixir implementations of the shared programming and mathematics exercises. |
| [`erlang`](erlang/README.md) | Shared exercises, Fibonacci implementations, HTTP server examples, and other Erlang samples. |
| [`gauche`](gauche/README.md) | Scheme exercises and examples of procedures, objects, methods, and slots. |
| [`go`](go/README.md) | Shared programming and mathematics exercises and a standalone Go example. |
| [`haskell`](haskell/README.md) | Shared exercises, reimplementations of Unix utilities, and control flow examples. |
| [`java`](java/README.md) | Shared exercises, Java collections and I/O, enterprise application examples, and Mahout. |
| [`js`](js/README.md) | Shared exercises, browser scripting, visualization, web frameworks, server-side JavaScript, and software validation. |
| [`julia`](julia/README.md) | Julia implementations of the shared programming and mathematics exercises. |
| [`kotlin`](kotlin/README.md) | Kotlin implementations of the shared programming and mathematics exercises. |
| [`lean`](lean/README.md) | Formal proofs, invalid proof examples, admitted statements, and lemma dependency verification. |
| [`llvm`](llvm/README.md) | Handwritten LLVM intermediate representation and native library calls. |
| [`lua`](lua/README.md) | Shared programming and mathematics exercises and a standalone Lua example. |
| [`nim`](nim/README.md) | Nim implementations of the shared programming and mathematics exercises. |
| [`ocaml`](ocaml/README.md) | OCaml implementations of the shared programming and mathematics exercises. |
| [`perl`](perl/README.md) | Shared exercises, a load test example, and Hatena-related scripts. |
| [`php`](php/README.md) | Shared exercises and standalone PHP programming examples. |
| [`pig`](pig/README.md) | Apache Pig tutorial scripts. |
| [`play`](play/README.md) | Generated Play Framework application projects. |
| [`python`](python/README.md) | Shared exercises, numerical and statistical computing, machine learning, information science, software validation, web development, and library examples. |
| [`r`](r/README.md) | Shared exercises, statistical analysis, graph analysis, machine learning, plotting, and mapping. |
| [`rails`](rails/README.md) | A historical generated Rails application and a database fixture extraction task. |
| [`ruby`](ruby/README.md) | Shared exercises, language features, web frameworks, data stores, scraping, text processing, infrastructure, and service integration. |
| [`rust`](rust/README.md) | Shared exercises and examples of stabilized Rust standard library APIs. |
| [`scala`](scala/README.md) | Shared exercises, standalone Scala examples, and iteration examples. |
| [`sh`](sh/README.md) | POSIX shell exercises and examples of shell behavior, system operations, and shell testing. |
| [`sql`](sql/README.md) | PostgreSQL setup and hard-drive data loading examples. |
| [`swift`](swift/README.md) | Swift implementations of the shared programming and mathematics exercises. |
| [`tex`](tex/README.md) | Japanese typesetting, mathematical notation, and Beamer presentation templates. |
| [`typescript`](typescript/README.md) | Shared exercises, adapter boundary verification, and additional TypeScript examples. |
| [`zig`](zig/README.md) | Zig implementations of the shared programming and mathematics exercises. |
| [`zsh`](zsh/README.md) | Zsh implementations of the shared programming and mathematics exercises. |
| [`doc`](doc/) | Repository-wide policy and license documents. |

There is no common internal layout for all technology directories. Their
contents reflect the language, platform, or subject under investigation. Some
directories contain only the shared exercises, while others contain standalone
files, library-specific examples, generated projects, or individual experiments
with their own documentation. Local constraints, such as the POSIX shell rule
in `sh`, are stated in the corresponding directory README.

## 4. Cross-Language Exercises

The `basics` and `math` sets use common problem specifications and deterministic
results to make implementations comparable across programming languages. The
comparison holds the problem, input data, and expected output constant while
allowing each language to express the solution using its own features and
conventions. This makes differences in implementation visible without changing
the computational task.

### The `basics` Directory

Most language directories contain a `basics` subdirectory with the same four
exercises:

| File | What it does |
| --- | --- |
| `fizzbuzz` | Prints FizzBuzz for 1 through 100. |
| `fibonacci` | Prints the first 20 Fibonacci numbers on one line. |
| `quicksort` | Sorts `5 3 8 4 2 7 1 10 9 6` and prints the result on one line. |
| `word_frequency` | Counts the words of a fixed sentence and prints them most frequent first, alphabetically within a tie. |

Every implementation of a given exercise prints exactly the same bytes. Each
uses the idioms of its own language rather than transcribing a single common
solution. The header comment of each file gives the command that runs or builds
it.

`sh`, `bash`, and `zsh` each contain their own shell-specific implementations.
The POSIX shell implementation has no array and uses `sort` and `uniq` to count
words. The Bash and Zsh implementations count words in associative arrays and
use `sort` to order the results.

The directories `actionscript`, `dot`, `lean`, `llvm`, `pig`, `play`, `rails`,
`sql`, and `tex` do not contain these exercise sets. Their examples have other
purposes or are organized around generated project structures.

### The `math` Directory

The same language directories contain a `math` subdirectory with the following
six exercises. These examples focus on integer arithmetic rather than the string
handling demonstrated in the `basics` set.

| File | What it does |
| --- | --- |
| `sieve` | Prints the primes below 100, found using the sieve of Eratosthenes. |
| `gcd_lcm` | Prints the greatest common divisor and least common multiple of four fixed pairs, by Euclid's algorithm. |
| `collatz` | Prints the start below 1000 whose Collatz sequence is the longest, and how many terms that sequence has. |
| `matrix` | Multiplies two fixed 3x3 integer matrices and prints the product, then its determinant. |
| `pascal` | Prints the first 10 rows of Pascal's triangle. |
| `modpow` | Prints the modular power of four fixed triples, by repeated squaring. |

They follow the same rules as `basics`: every language produces identical
output bytes, reads no command-line arguments or standard input, and uses
fixed data defined in the source file. All exercises use integer arithmetic
exclusively, so differences in floating-point formatting cannot affect the
output. All values remain within the range of a 64-bit integer.

The Python, Ruby, and R directories already contained unrelated mathematical
examples before the shared set was introduced. Only the six exercises listed
above belong to the shared `math` set. The other mathematical examples retain
their own purposes and specifications.

### Comparing Implementations

The common output establishes a basis for comparing language-specific
implementations. The code can be examined for differences in type representation,
control flow, function composition, collection handling, and the use of standard
library facilities. Identical output for the specified exercises establishes
agreement for those inputs. It does not establish equivalence for arbitrary
inputs or constitute a performance benchmark.

## 5. Running and Exploring the Examples

Start with the directory index in Section 3 and open the README for the
language or technology of interest. Its local index provides links to the
individual examples. Where an experiment has its own README, that README
describes the experiment's purpose, requirements, execution procedure,
expected results, and limitations. Standalone source files may include their
build or execution commands in their header comments.

Execution requirements depend on the individual example. Some use only a
language's standard library, while others require a particular package,
compiler, framework, database, or external service. Follow the requirements of
the specific example rather than installing a repository-wide set of
dependencies. Where a verified execution environment is recorded, distinguish
it from the requirements for running the example.

Read the local documentation and source before executing an example. Pay
particular attention to examples involving system operations, security probes,
external services, files, or databases. Historical examples may depend on
older execution environments or interfaces. Their presence does not imply that
they have been verified with current versions of those environments.

<a name="3-design-philosophy"></a>

## 6. Design Philosophy

Each example is written for a specific exploratory purpose. Its scope,
implementation, documentation, and verification should be appropriate to
what it is intended to demonstrate or investigate.

A small program may demonstrate one language feature, while a comparative
implementation may hold the inputs and expected results constant to expose
differences between approaches. A computational experiment may define a
mathematical model, measure a property, or test a hypothesis under specified
conditions. The conclusions of such an experiment are limited by its
assumptions, inputs, and verification method.

The experimental nature of the repository allows implementations to remain
focused on their original purpose without requiring further development
into reusable libraries, supported tools, or complete applications.

The repository preserves historical examples as records of prior technical
work. An older interface or implementation remains useful for understanding
what was explored at the time. Incomplete prototypes, failed experiments, and
intentionally invalid examples can also illustrate the limits of a method or
technology.

The repository is not maintained as a packaged release or a production
toolset. Production readiness, general backward compatibility, and continuous
compatibility with the latest dependency versions are not guaranteed. No
`doc/VERSIONS` changelog is kept because the repository has no shared release
version. Its development history is recorded in Git commits.

## 7. Documentation and Contribution Policy

This README describes the repository as a whole and indexes its top-level
directories. Language and technology READMEs explain their subjects, maintain
the indexes of their own contents, and state any local constraints. Individual
experiment documentation and source headers describe the details of particular
implementations and their execution. The specifications of the shared `basics`
and `math` exercises are maintained in Section 4 of this README.

[`doc/POLICY.md`](doc/POLICY.md) states the repository-wide rules for new
contributions: how the repository is organized and named, what source code and
documentation are expected to convey, security and privacy, safety, and how a
change is scoped. It sets minimum requirements for contributions, not a
release quality gate. It is independent of the policies of other repositories.

<a name="4-primary-branch"></a>

## 8. Primary Branch

This repository uses `master` as its primary branch name.

The name is used solely as a technical identifier, following the long-standing
convention historically used by Git. It does not express or imply any
association with racism, slavery, discrimination, or any political or social
ideology.

<a name="5-license"></a>

## 9. License

This repository is dual licensed under the
[GPL version 3](https://www.gnu.org/licenses/gpl-3.0.html) or the
[LGPL version 3](https://www.gnu.org/licenses/lgpl-3.0.html), at your option.
For full details, please refer to [doc/LICENSE.md](doc/LICENSE.md). See also
[doc/COPYING](doc/COPYING) and [doc/COPYING.LESSER](doc/COPYING.LESSER) for the
complete license texts.
