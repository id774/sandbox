# Sandbox

Sandbox is a personal collection of implementations, experiments, and technical
studies across programming languages, computer science, mathematics, and related
computational disciplines. Its contents range from small standalone programs
and comparable exercises in different languages to computational experiments
that examine specific mathematical and technical questions.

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

The repository brings together practical programming examples and experiments
that use computation to investigate how algorithms, mathematical models, and
software systems behave. It provides examples of language features and library
interfaces, implementations of established computational methods, comparisons
between alternative implementations, and experiments that test properties of
specific models or systems under defined conditions.

Several kinds of investigation coexist here. Small programs illustrate a
particular language feature or algorithm. Related examples compare the same
problem across languages or technologies. More substantial computational
experiments define inputs, evaluate results against mathematical or technical
expectations, and document their limitations. The repository also retains older
implementations as records of the technologies and approaches explored at the
time.

These examples form an experimental workspace rather than a maintained product
or a collection of supported utilities. The separate
[`scripts`](https://github.com/id774/scripts) repository serves as a curated,
policy-driven collection of reusable tools.

## 2. Areas of Exploration

The following areas describe the contents by subject rather than by programming
language. A single experiment may belong to several areas. The linked examples
illustrate the scope of each area, while the directory READMEs provide more
detailed indexes of the individual implementations.

### 2.1 Programming Languages

The language directories provide examples of syntax, functions, control flow,
types, object models, and standard library facilities. Implementations of the
same exercises make it possible to examine how different languages express
iteration, recursion, collection processing, and arithmetic. Additional
examples investigate language-specific facilities, such as object and method
behavior in [Gauche](gauche/README.md) and newly stabilized standard library
APIs in [Rust](rust/rust_1_99/).

### 2.2 Algorithms and Data Structures

The examples implement sorting, word counting, prime generation, integer
algorithms, and other deterministic computational procedures. Related
experiments examine reachability in [forced-mate positions](python/forced_mate_reachability/)
and under [finite computational resources](python/finite_resource_reachability/).
[Graph analysis](r/igraph/) and
[dependency graph comparison](python/dependency_graph_comparison/) extend these
examples to relationships among connected elements and the consequences of
changes to those relationships.

### 2.3 Mathematics and Numerical Computing

Mathematical examples cover integer arithmetic, matrix operations, determinants,
modular exponentiation, and finite-field calculations. Experiments using
numerical libraries examine how mathematical formulations and computational
methods affect the results of an implementation. Examples include
[matrix transform comparison](python/matrix_transform_comparison/),
[time-dependent low-rank approximation](python/time_dependent_low_rank/), and
[spectral reflectance reconstruction](python/spectral_reconstruction/). They
address questions such as computational equivalence, approximation, and the
relationship between available observations and the recovery of unknown values.

### 2.4 Probability, Statistics and Data Analysis

The Python and R directories contain examples of statistical analysis, data
processing, and visualization, including implementations using
[statsmodels](python/statsmodels/) and [R's statistical facilities](r/stats/).
Individual experiments examine
[two-region stochastic processes](python/two_region_stochastic_process/) and
[continuous-time Markov chain rate estimation](python/ctmc_rate_estimation/).
They use specified models and observations to examine the properties of
stochastic processes and statistical estimation.

### 2.5 Machine Learning and Information Science

The repository contains machine learning and natural language processing
examples, including implementations using [scikit-learn](python/sklearn/),
[TensorFlow](python/tensorflow/), and [MeCab](python/MeCab/). More focused
experiments investigate [recurrent-state quantization](python/recurrent_quantization_error/),
[linear unlearning](python/grad_diff_linear/),
[vocabulary selection](python/vocabulary_optimization/), and
[information leakage through joint observations](python/joint_observation_leakage/).
Quantum information examples include
[Bell-pair entropy under SWAP operations](python/bell_swap_entropy/) and
[commutator uncertainty](python/commutator_uncertainty/).

### 2.6 Formal Methods and Mathematical Logic

The [Lean examples](lean/README.md) illustrate the distinction between checking
concrete cases, proving a general mathematical statement, rejecting an invalid
proof, and admitting a statement through an unproved assumption. The
[lemma dependency experiment](lean/lemma_dependency/) examines how changing a
lemma affects the availability of subsequent proofs and how a counterexample
can establish the limits of a proposed statement. These examples complement the
numerical experiments by examining logical validity through formal proof
checking rather than numerical agreement alone.

### 2.7 Systems Programming and Security

The C and shell directories contain examples involving processes, sockets,
interprocess communication, system behavior, and historical security probes.
The [C directory](c/README.md) also includes a standalone cryptographic format
verification experiment. Other examples investigate
[WebAuthn assertion validation](python/webauthn_validation/),
[authorization acceptance criteria](js/authorization_acceptance_gate/), and
[permission and dependency impact](python/permission_dependency_impact/).
These experiments examine the conditions under which a system operation,
security check, or authorization decision is valid.

### 2.8 Web Technologies and Application Development

The [JavaScript directory](js/README.md) contains browser examples, server-side
implementations, and samples of both historical and newer web frameworks. Its
framework comparison distinguishes rendering approaches, application state,
routing, execution environments, and the roles of client-side and server-side
components. The repository also contains Python and Ruby web framework examples,
Java enterprise application examples, and generated Rails and Play projects.

### 2.9 Software Engineering

Several experiments examine the correctness of software processes and the
criteria used to evaluate changes. Examples include
[model equivalence](python/model_equivalence/),
[migration judge validation](python/migration_judge_validation/),
[workflow reliability](python/agent_workflow_reliability/),
[handoff validation](python/agent_handoff_validation/), and
[adapter boundaries](typescript/adapter_boundary/). They investigate questions
such as whether observed results establish equivalence, whether a validation
procedure can distinguish acceptable and unacceptable outcomes, and whether
information and responsibilities remain consistent across system boundaries.

### 2.10 Databases and Data Engineering

The repository includes examples of relational and nonrelational data stores,
data serialization, data import, and integration with external systems. The
[SQL directory](sql/README.md) contains PostgreSQL setup examples and a data
loading exercise based on published hard-drive data. Additional examples use
[SQLAlchemy](python/sqlalchemy/), [Redis](ruby/redis/), and data processing tools
in the [Pig directory](pig/README.md).

### 2.11 Compilers and Language Interoperability

The [LLVM directory](llvm/README.md) contains handwritten intermediate
representation examples that call native library functions. The C and C++
directories contain native extensions for Ruby and Python, illustrating how code
written in one language can expose functionality to another. Other examples
connect language environments, including [Python and R](python/r/) and
[Ruby and Python](ruby/python/).

### 2.12 Technical Documentation and Visualization

Examples of technical presentation include [Graphviz](dot/README.md) for graph
representation and [TeX](tex/README.md) for mathematical notation, Japanese
text, and presentation documents. The repository also contains data and
information visualization examples using [D3](js/d3js/),
[Matplotlib](python/matplotlib/), and [ggplot2](r/ggplot2/).

<a name="2-directory-structure"></a>

## 3. Repository Structure

The top-level implementation directories are organized by language, platform,
or technology. For each of these directories, the link below leads to its
README, which introduces the technology and describes the examples in that
directory. The `doc` link leads to the directory containing repository-wide
policy and license documents. The subject areas in Section 2 provide another
way to find related experiments across the implementation directories.

| Directory | Contents |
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
in [`sh`](sh/README.md), are stated in the corresponding directory README.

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

Start with the README for the language or technology of interest, or follow the
subject links in Section 2. A directory README describes its contents and points
to the individual examples. Where an experiment has its own README, that
README describes the experiment's purpose, requirements, execution procedure,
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

The scope of an example follows the question it investigates. A small program
may demonstrate one language feature, while a comparative implementation may
hold the inputs and expected results constant to expose differences between
approaches. A computational experiment may define a mathematical model,
measure a property, or test a hypothesis under specified conditions. The
conclusions of such an experiment are limited by its assumptions, inputs, and
verification method.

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

This README describes the repository as a whole. Language and technology
READMEs introduce their subjects, index the corresponding directories, and
state any local constraints. Individual experiment documentation and source
headers describe the details of particular implementations and their execution.
The specifications of the shared `basics` and `math` exercises are maintained
in Section 4 of this README.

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
