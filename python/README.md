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
standard library behavior, such as generators, argument forms, and date
handling.

### Cross-Language Exercises

The repository README defines the common [programming
exercises](../README.md#the-basics-directory) and [mathematical
exercises](../README.md#the-math-directory). The six shared mathematical
exercises are stored alongside older mathematical examples.

| Directory | Description |
| --- | --- |
| [`basics`](basics/) | Shared programming exercises implemented in Python. |
| [`math`](math/) | Shared mathematical exercises implemented in Python. |

### Mathematics and Numerical Computing

| Path | Description |
| --- | --- |
| [`math/elliptic_curve_points.py`](math/elliptic_curve_points.py) | Counts elliptic-curve points over small prime fields and checks Frobenius traces, local-factor denominators, and the Hasse bound. |
| [`boolean_function_influence`](boolean_function_influence/README.md) | Examines variance, squared bit-flip influence, and degree conditions for Boolean functions. |
| [`matrix_transform_comparison`](matrix_transform_comparison/README.md) | Compares dense matrix-vector products with shared sums and direct DFT with NumPy FFT. |
| [`distance_coordinate_reconstruction`](distance_coordinate_reconstruction/README.md) | Reconstructs coordinates from pairwise distances with classical MDS and Procrustes alignment and checks ambiguity under one, two, and three known anchors. |
| [`spectral_reconstruction`](spectral_reconstruction/README.md) | Examines observation matrix rank, nullity, and noise amplification in spectral reflectance reconstruction. |
| [`time_dependent_low_rank`](time_dependent_low_rank/README.md) | Examines SVD truncation errors, sufficient ranks, spectral decay, and fixed-basis versus optimal approximations for time-dependent matrices. |
| [`phase_transport`](phase_transport/README.md) | Checks cycle products and non-tree edge residuals for local and global consistency on periodic grids. |
| [`particle_structure`](particle_structure/README.md) | Compares centroid velocity and proximity-graph amplitude for particle transitions and reciprocal and nonreciprocal interactions. |
| [`relativistic_aberration`](relativistic_aberration/README.md) | Compares relativistic aberration with two-focus spheroidal projection and evaluates numerical errors and signal travel time bounds. |
| [`translation_decay_reversal`](translation_decay_reversal/README.md) | Calculates when an intervention that increases both translation and mRNA decay stops raising protein production, and compares the closed-form time with numerical integration and with the later reversal of the protein level. |
| [`hidden_variable_history`](hidden_variable_history/README.md) | Compares one-step prediction errors of a two-variable linear system with a hidden variable when older observations are omitted and when the hidden variable is restored from two consecutive observations. |
| [`previous_observation_input`](previous_observation_input/README.md) | Compares one-step prediction errors of linear predictions fitted with one or two consecutive observations when a system has a hidden variable, with and without observation noise, and checks the matrix rank for a single training series. |
| [`numpy`](numpy/) | Numerical arrays and array operations. |
| [`scipy`](scipy/) | Scientific computing examples. |

### Probability, Statistics, and Simulation

| Directory | Description |
| --- | --- |
| [`ctmc_rate_estimation`](ctmc_rate_estimation/README.md) | Estimates transition rates from failure occupancy and failure holding time in a continuous-time Markov chain. |
| [`two_region_stochastic_process`](two_region_stochastic_process/README.md) | Compares integrated autocorrelation times and inter-region correlations against continuous- and discrete-time references. |
| [`causal_identification`](causal_identification/README.md) | Compares observational statistics and intervention effects for linear Gaussian causal models with the same observational distribution. |
| [`growth_identification`](growth_identification/README.md) | Compares three models with identical growth before external support stops, recovers the self-reinforcement coefficient and the depreciation rate from growth rates, and shows how the difference between two resource levels affects the estimation error. |
| [`cross_domain_prediction`](cross_domain_prediction/README.md) | Compares within-task and cross-task linear prediction with and without adjustment for an observed confounder. |
| [`differential_privacy_clipping`](differential_privacy_clipping/README.md) | Compares clipping and noise errors in differentially private mean release and selects clipping thresholds by expected squared error. |
| [`wasserstein_distribution_comparison`](wasserstein_distribution_comparison/README.md) | Compares means, variances, and first- and second-order Wasserstein distances between discrete distributions and checks a difference-detection condition based on estimation error bounds. |
| [`selective_verification`](selective_verification/README.md) | Compares acceptance policies, conditional error rates, sampling errors, and score-threshold choices under coverage constraints. |
| [`reading_frame_null_models`](reading_frame_null_models/README.md) | Counts stop codons in shifted reading frames that silent substitutions can remove and compares synonymous codon sampling with within-gene codon permutation as null models for the length of those frames. |
| [`self_correction`](self_correction/README.md) | Calculates the initial accuracy below which one self-correction pass raises the expected accuracy and compares exact binomial test decisions across evaluation sizes. |
| [`stop_signal_evaluation`](stop_signal_evaluation/README.md) | Evaluates a signal for stopping language model reasoning by comparing the answers obtained by stopping and by continuing, and calculates the net value of continuing, its confidence interval, and the number of questions needed. |
| [`check_cost_limit`](check_cost_limit/README.md) | Calculates the check cost below which verifying only the flagged answers of a language model has the lowest expected error rate plus cost, compares four verification policies, and shows how the number of evaluated questions affects the decision to add the check. |
| [`zero_detection`](zero_detection/README.md) | Calculates the upper limit of an occurrence rate and the required number of checks when a check detects nothing, includes the lower confidence limit of the sensitivity measured by injecting known anomalies, and shows the error rate when the sensitivity is omitted. |
| [`statsmodels`](statsmodels/) | Statistical modeling examples. |
| [`simpy`](simpy/) | Discrete-event simulation examples. |
| [`talib`](talib/) | Technical analysis examples. |

### Algorithms, Graph Theory, and Formalization

| Directory | Description |
| --- | --- |
| [`forced_mate_reachability`](forced_mate_reachability/README.md) | Compares path reachability with forced mate through finite-state retrograde analysis. |
| [`finite_resource_reachability`](finite_resource_reachability/README.md) | Checks key-search estimates, integer representation bounds, and toy proof verification. |
| [`math_catalogue_check`](math_catalogue_check/README.md) | Compares published family and manuscript counts with Lean formalization metadata. |
| [`dependency_graph_comparison`](dependency_graph_comparison/README.md) | Counts labeled simple undirected graph candidates and checks complete-graph and path-graph edge counts. |
| [`directed_graph_change_measurement`](directed_graph_change_measurement/README.md) | Compares Euclidean amplitude, signed edge-count changes, and exact edge changes for directed binary graphs. |
| [`networkx`](networkx/) | Graph analysis examples. |

### Machine Learning

| Directory | Description |
| --- | --- |
| [`chainer`](chainer/) | Chainer machine learning examples. |
| [`tensorflow`](tensorflow/) | TensorFlow machine learning examples. |
| [`sklearn`](sklearn/) | Scikit-learn machine learning examples. |
| [`machine-learning`](machine-learning/) | Machine learning examples. |
| [`decision_tree`](decision_tree/) | Decision tree examples. |
| [`naivebayes`](naivebayes/) | Naive Bayes examples. |
| [`cluster`](cluster/) | Clustering examples. |
| [`huggingface`](huggingface/README.md) | Hugging Face examples. |
| [`recurrent_quantization_error`](recurrent_quantization_error/README.md) | Compares local mean squared error, error persistence, and final output error under recurrent-state quantization. |
| [`engram_fixed_lookup`](engram_fixed_lookup/README.md) | Checks reference-table byte equality and the effects of backbone weight changes on scores and argmax token selection. |
| [`grad_diff_linear`](grad_diff_linear/README.md) | Compares forgetting loss and output root mean square against a retrained linear regression model. |
| [`synaptic_compensation`](synaptic_compensation/README.md) | Compares proportional weight-update convergence and bounded output compensation. |
| [`reasoning_trace_coverage`](reasoning_trace_coverage/README.md) | Compares per-tier problem coverage and accepted trace counts when only successful reasoning traces are kept, under uniform and gain-based trial allocation and step-level regeneration. |
| [`sgd_batch_size_mse`](sgd_batch_size_mse/README.md) | Compares the remaining initial error and the accumulated gradient noise in the final SGD mean squared error across batch sizes under a fixed sample budget, with fixed and proportionally scaled learning rates. |

### Information Theory and Quantum Information

| Directory | Description |
| --- | --- |
| [`attribute_leakage`](attribute_leakage/README.md) | Compares total variation and binary-label identification accuracy under wording probabilities, label permutation, and phrase standardization. |
| [`joint_observation_leakage`](joint_observation_leakage/README.md) | Compares individual, joint, and conditional mutual information for binary probability distributions. |
| [`quantum_shogi_hall`](quantum_shogi_hall/README.md) | Uses Hall subset checks to remove unsupported piece-kind candidates. |
| [`bell_swap_entropy`](bell_swap_entropy/README.md) | Interleaves distant Bell pairs with adjacent SWAP operations and checks prefix entropy and depth. |
| [`commutator_uncertainty`](commutator_uncertainty/README.md) | Checks Robertson-Schrodinger residuals and state-dependent commutator bounds. |
| [`entanglement_cost_bound`](entanglement_cost_bound/README.md) | Calculates a lower bound on the entanglement cost of a multi-qubit state from two-qubit density matrices by selecting disjoint pairs, and compares it with the exact costs of pure states. |

### Software Engineering and Verification

| Directory | Description |
| --- | --- |
| [`model_equivalence`](model_equivalence/README.md) | Compares deterministic model implementations through exact equality, numerical tolerances, fixed scenarios, and independent invariants. |
| [`migration_judge_validation`](migration_judge_validation/README.md) | Compares judges of process observations and measures false acceptance and false rejection. |
| [`context_retention`](context_retention/README.md) | Compares newest-first and required-first history selection under a character budget. |
| [`warning_state`](warning_state/README.md) | Compares warning-state updates when reports arrive late, are corrected, or targets are disabled and re-enabled. |
| [`warning_threshold`](warning_threshold/README.md) | Compares single and double warning thresholds under asymmetric error losses and switching costs. |
| [`agent_handoff_validation`](agent_handoff_validation/README.md) | Checks required JSON delivery fields before evaluating a fixed return window. |
| [`agent_workflow_reliability`](agent_workflow_reliability/README.md) | Compares conditional stage success, failure detection, repair success, and simulated completion rates with analytical probabilities. |
| [`citation_contract`](citation_contract/README.md) | Checks citation identifiers, SHA-256-bound support reviews, and acceptance, review, or rejection outcomes. |
| [`capacity_maintainability`](capacity_maintainability/README.md) | Calculates the required initial capacity margin and maximum maintainable horizon under bounded changes in demand and capacity. |
| [`state_burden`](state_burden/README.md) | Compares state convergence and burden under decay, initial-state preservation, a forced fixed point, and saturation. |
| [`model_release_cash_flow`](model_release_cash_flow/README.md) | Compares fictional monthly cash balances, minimum liquidity, and the effects of changes in compute payments when a release is delayed. |

### Security and Privacy

| Directory | Description |
| --- | --- |
| [`webauthn_validation`](webauthn_validation/README.md) | Checks assertion signatures, credential ownership, request and session binding, challenge use, and single-process concurrency. |
| [`personal_data_impact_trace`](personal_data_impact_trace/README.md) | Identifies datasets recorded on a selected system and traces upstream transfers. |
| [`permission_dependency_impact`](permission_dependency_impact/README.md) | Compares writable resource scope and mandatory dependency outage scope before and after boundary changes. |
| [`unauthorized_disclosure_evaluation`](unauthorized_disclosure_evaluation/README.md) | Counts successful runs without an unauthorized disclosure, compares three ways to check permission, and calculates the possible range of the count from two totals. |

### Web Frameworks and Servers

| Directory | Description |
| --- | --- |
| [`bottle`](bottle/) | Bottle web framework examples. |
| [`cherrypy`](cherrypy/) | CherryPy web framework examples. |
| [`flask`](flask/) | Flask web framework examples. |
| [`web.py`](web.py/) | web.py framework examples. |
| [`simplemeserv`](simplemeserv/) | Server examples. |
| [`apache2`](apache2/) | Apache HTTP Server integration examples. |
| [`xml-rpc`](xml-rpc/) | XML-RPC examples. |

### Data Processing, Databases, and Interoperability

| Directory | Description |
| --- | --- |
| [`pandas`](pandas/) | Tabular data processing examples. |
| [`csv`](csv/) | CSV data examples. |
| [`json`](json/) | JSON data examples. |
| [`config`](config/) | Configuration data examples. |
| [`sqlalchemy`](sqlalchemy/) | SQLAlchemy database examples. |
| [`sqlite_vec`](sqlite_vec/README.md) | Binary-quantized vector search using sqlite-vec. |
| [`temporal_memory`](temporal_memory/README.md) | SQLite-backed temporal state history and reconstruction of the state valid at a given time. |
| [`r`](r/) | Python and R interoperability examples. |

### Natural Language and Text Processing

| Directory | Description |
| --- | --- |
| [`MeCab`](MeCab/) | MeCab morphological analysis examples. |
| [`CaboCha`](CaboCha/) | CaboCha dependency parsing examples. |
| [`nlp`](nlp/) | Natural language processing examples. |
| [`text-mining`](text-mining/) | Text mining examples. |
| [`BeautifulSoup`](BeautifulSoup/) | HTML parsing examples. |
| [`langchain`](langchain/README.md) | LangChain examples. |
| [`vocabulary_optimization`](vocabulary_optimization/README.md) | Compares exhaustive, frequency-based, and greedy vocabulary selection through minimum token counts and lower-bound guarantees. |

### Visualization and Imaging

| Directory | Description |
| --- | --- |
| [`matplotlib`](matplotlib/) | Matplotlib plotting examples. |
| [`pylab`](pylab/) | Pylab plotting examples. |
| [`pil`](pil/) | Image processing examples using PIL. |

### Standard Library and Development Tools

| Directory | Description |
| --- | --- |
| [`doctest`](doctest/) | Doctest examples. |
| [`nose`](nose/) | Nose testing examples. |
| [`distutils`](distutils/) | Distutils examples. |
| [`optparse`](optparse/) | Command-line option parsing examples. |
| [`subprocess`](subprocess/) | Subprocess examples. |
| [`loadpath`](loadpath/) | Module search path examples. |

### System Integration and Automation

| Directory | Description |
| --- | --- |
| [`email`](email/) | Email handling examples. |
| [`sendgrid`](sendgrid/) | SendGrid integration examples. |
| [`libvirt`](libvirt/) | Libvirt integration examples. |
| [`mpi4py`](mpi4py/) | Message passing with mpi4py. |
| [`tkinter`](tkinter/) | Tkinter GUI examples. |
| [`webdriver`](webdriver/) | Browser automation examples using WebDriver. |

## Notes

Snippets target whichever interpreter and library versions were current when they
were written, so some no longer run as is. See the repository [README](../README.md)
for the sandbox policy.
