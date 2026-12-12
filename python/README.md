# Python

## Overview

Python is a high-level, general-purpose programming language distinguished by
an emphasis on code readability and a comparatively compact syntax. It is
dynamically typed and interpreted, combines strong typing with duck typing, and
supports procedural, object-oriented, and functional styles within a single
language.

## History

Python's design began in the late 1980s with Guido van Rossum at the Centrum
Wiskunde & Informatica (CWI) research institute in the Netherlands, with
implementation starting in December 1989. Van Rossum had previously spent
several years working on the ABC programming language, and ABC's design was a
major influence on Python's own. He first published the language's code
publicly in February 1991 as Python 0.9.0, by which point it already included
classes with inheritance, exception handling, functions, and core data types
such as list, dict, and str. The name Python was chosen after the British
comedy group Monty Python, whose work Van Rossum enjoyed. The language's most
consequential later event was the release of Python 3.0 in December 2008, a
deliberately backward-incompatible revision meant to correct design flaws that
could not be fixed while keeping full compatibility with the Python 2 line. The
resulting transition was long: Python 2 continued to receive releases until
version 2.7.18 in 2020, and later Python 3 releases shipped a 2to3 conversion
utility to help migrate existing code.

## Language design and characteristics

Python uses indentation, rather than braces or keywords, to delimit blocks,
reflecting a broader design philosophy that favors readability and generally
prefers a single, obvious way to perform a given task. Variables are not
declared with fixed types. Type checking happens at run time, and Python is
generally described as strongly typed even though that checking is dynamic
rather than static, with duck typing used to judge whether an object suits a
given purpose by the methods and attributes it provides rather than by its
declared type. Its object model treats everything — including functions,
classes, and modules, not only ordinary data — as an object. On top of this
base, the language accommodates procedural code, object-oriented code built
around classes and inheritance, and functional-style code using constructs such
as first-class functions.

## Implementation and ecosystem

Python's memory management combines automatic reference counting with a
cycle-detecting garbage collector, so most objects are freed as soon as their
reference count reaches zero while the collector separately reclaims reference
cycles that counting alone cannot free. CPython, written in a combination of C
and Python, is the language's reference implementation and remains its default
and most widely used one. Alternative implementations include PyPy, which uses
just-in-time compilation and frequently runs faster than CPython, and Jython,
which targets the Java Virtual Machine and lets Python code use Java classes
directly. Language development proceeds mainly through the Python Enhancement
Proposal (PEP) process, in which proposals for new features or documented
design decisions are reviewed by the community and overseen by a Steering
Council. The nonprofit Python Software Foundation, launched in March 2001,
supports this process, holds the language's intellectual property, funds
development work, and organizes events such as PyCon. Third-party distribution
runs through the Python Package Index (PyPI), also known as the Cheese Shop,
which by 2025 hosted several hundred thousand packages.

## Uses and influence

Python is used as a general-purpose scripting language for automation and small
programs, as a language for web development, and, through its data-science
ecosystem, for scientific computing, data analysis, and machine learning. Its
extensive standard library and its suitability for adding programmable
interfaces to existing applications are commonly cited as reasons for its
adoption in these areas.

## Installation

### Debian

```sh
sudo apt update
sudo apt install python3
```

### macOS

```sh
brew install python
```

## References

- [Wikipedia: Python (programming language)](https://en.wikipedia.org/wiki/Python_(programming_language))

Python experiments, from small language exercises to library and framework trials.

## Layout

Files directly under this directory are single-topic exercises on language and
standard library behavior, such as generators, argument forms, and date handling.

Subdirectories group experiments by library or theme:

- Cross-language exercise sets: `basics` and `math`, described in the
  repository [README](../README.md#the-basics-directory). The six files of the
  `math` set sit among the older snippets already in `math`.
- Finite-field arithmetic: `math/elliptic_curve_points.py` counts points on
  `y^2 = x^3 - x` over four small prime fields, computes Frobenius traces
  and local-factor denominators, and checks expected values and the Hasse bound.
- Web frameworks and servers: `bottle`, `cherrypy`, `flask`, `web.py`,
  `simplemeserv`, `apache2`, `xml-rpc`
- Numeric and scientific: `numpy`, `scipy`, `pandas`, `statsmodels`, `talib`,
  `simpy`, `mpi4py`
- Numerical verification: `model_equivalence`, which compares two deterministic
  model implementations with exact equality, numerical tolerances, fixed
  scenarios, and independent invariants.
- Migration judge validation: `migration_judge_validation`, which compares
  three judges against 21 fixed process-observation cases and measures
  false acceptance and false rejection with 16 unit tests.
- Time-dependent low-rank approximation: `time_dependent_low_rank`, which
  checks SVD truncation errors, sufficient ranks from uniform spectral decay
  and nuclear-norm bounds, minimum ranks for fixed time-dependent matrices,
  and fixed-basis versus optimal rank-one errors.
- Matrix transform comparison: `matrix_transform_comparison`, which compares
  dense matrix-vector products with shared sums and direct DFT with NumPy
  FFT at four fixed input sizes using numerical tolerances.
- Spectral reflectance reconstruction: `spectral_reconstruction`, which
  compares observation matrix rank, nullity, and noise amplification under
  three illumination conditions with equal total intensity.
- Vocabulary selection optimization: `vocabulary_optimization`, which compares
  exhaustive, frequency-based, and greedy selection by minimum token count
  and lower-bound guarantees in three fixed cases with 16 built-in checks.
- Boolean function influence: `boolean_function_influence`, which checks
  variance, squared bit-flip influence, and degree conditions for the bit mean,
  normalized sum, and odd-sized majority over all Boolean inputs.
- Forced-mate reachability: `forced_mate_reachability`, which compares
  path reachability with forced mate using finite-state retrograde analysis.
- Recurrent-state quantization: `recurrent_quantization_error`, which compares
  local MSE, error persistence, and final output error under fixed error
  directions and quantization intervals.
- Fixed Engram lookup: `engram_fixed_lookup`, which checks reference-table
  byte equality and the effects of Backbone weight changes on scores and
  `argmax` token selection.
- Linear GradDiff unlearning: `grad_diff_linear`, which compares
  forgetting loss and output RMS against a retrained linear regression model.
- Two-region stochastic time series: `two_region_stochastic_process`, which
  compares simulated integrated autocorrelation times and inter-region
  correlations against continuous- and discrete-time reference values.
- Two-state CTMC rate estimation: `ctmc_rate_estimation`, which compares
  stationary failure occupancy and mean failure holding time and recovers
  transition rates in three seeded cases with ten built-in checks.
- Mathematics catalogue checking: `math_catalogue_check`, which compares
  published family and manuscript counts with Lean formalization metadata.
- Finite-resource computation: `finite_resource_reachability`, which checks
  key-search estimates, integer representation bounds, and toy proof verification.
- Agent context retention: `context_retention`, which compares newest-first
  and required-first history selection under a fixed character budget.
- Warning state updates: `warning_state` compares three rules for updating
  warnings when reports arrive late, reports are corrected, or targets are
  disabled and re-enabled. The experiment includes 14 unit tests.
- Warning threshold comparison: `warning_threshold`, which compares single
  and double thresholds using asymmetric error losses and switching costs,
  with eleven built-in checks of decisions and cumulative expected losses.
- Agent handoff validation: `agent_handoff_validation`, which checks required
  JSON delivery fields before evaluating a fixed 30-day return window.
- Agent workflow reliability: `agent_workflow_reliability`, which compares
  conditional stage success, failure detection, repair success, and simulated
  workflow completion rates against analytical probabilities.
- Citation verification: `citation_contract`, which checks citation IDs, 
  SHA-256-bound support reviews, and acceptance, review, or rejection outcomes.
- WebAuthn validation: `webauthn_validation`, which checks assertion
  signatures, credential ownership, request and session binding, challenge
  use, and single-process concurrency with 21 tests.
- Quantum shogi capacity projection: `quantum_shogi_hall`, which uses Hall
  subset checks to remove unsupported piece-kind candidates.
- Bell-pair SWAP entropy: `bell_swap_entropy`, which interleaves distant
  Bell pairs using adjacent SWAP operations and checks prefix entropy and depth.
- Commutator uncertainty residual: `commutator_uncertainty`, which checks
  Robertson-Schrodinger residuals and state-dependent commutator bounds.
- Personal data tracing: `personal_data_impact_trace`, which identifies
  datasets recorded on a selected system and traces upstream transfers.
- Generated-text attribute identification: `attribute_leakage`, which
  compares total variation and binary-label identification accuracy under
  fixed wording probabilities, label permutation, and phrase standardization.
- Joint-observation information leakage: `joint_observation_leakage`, which
  compares individual, joint, and conditional mutual information for four
  fixed binary probability distributions.
- Permission and dependency impact: `permission_dependency_impact`, which
  compares writable resource scope and mandatory dependency outage scope
  before and after fixed boundary changes.
- Dependency graph counts: `dependency_graph_comparison`, which calculates
  labeled simple undirected graph candidates and verifies edge counts for
  complete and path graphs at fixed vertex counts.
- Directed graph change measurement: `directed_graph_change_measurement`, which
  compares Euclidean amplitude, signed edge-count changes, and exact added or
  removed edges over four updates of a fixed directed binary graph.
- Phase transport consistency: `phase_transport`, which checks cycle products
  and non-tree edge residuals and compares local and global consistency on
  periodic grids with 14 unit tests.
- Particle structure measurement: `particle_structure`, which compares
  centroid velocity and proximity-graph amplitude for fixed particle
  transitions and one-step reciprocal and nonreciprocal interactions.
- Capacity maintainability: `capacity_maintainability`, which calculates the
  required initial capacity margin and maximum maintainable horizon under
  bounded demand increases and capacity additions.
- State burden: `state_burden`, which compares state convergence and burden
  under decay, initial-state preservation, a forced fixed point, and
  saturation.
- Synaptic compensation: `synaptic_compensation`, which compares proportional
  weight-update convergence and bounded output compensation in fixed cases.
- Model release-delay cash flow: `model_release_cash_flow`, which verifies
  three fictional monthly cash balances, the minimum liquidity condition,
  and the effect of reducing the final month's compute payment.
- Machine learning: `chainer`, `tensorflow`, `sklearn`, `machine-learning`,
  `decision_tree`, `naivebayes`, `cluster`, `networkx`, `huggingface`
- Text processing and NLP: `MeCab`, `CaboCha`, `nlp`, `text-mining`, `BeautifulSoup`, `langchain`
- Plotting and imaging: `matplotlib`, `pylab`, `pil`
- Data formats and messaging: `csv`, `json`, `config`, `email`, `sendgrid`
- Databases and interop: `sqlalchemy`, `libvirt`, `r`, `temporal_memory`,
  `sqlite_vec`, a binary-quantized vector search sample for sqlite-vec
- Standard library and tooling: `doctest`, `nose`, `distutils`, `optparse`,
  `subprocess`, `loadpath`
- GUI and browser automation: `tkinter`, `webdriver`

## Notes

Snippets target whichever interpreter and library versions were current when they
were written, so some no longer run as is. See the repository [README](../README.md)
for the sandbox policy.
