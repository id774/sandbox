# Ruby

## Overview

Ruby is a general-purpose, dynamically typed programming language built around the idea that every value, including numbers and other primitives, is an object that responds to messages. It supports procedural, object-oriented, and functional styles at once, and its syntax favors readability and concision over ceremony. The language is most closely associated with scripting tasks and, later, web application development, where its expressiveness and its blocks-and-iterators style of collection handling are frequently cited as distinguishing traits.

## History

Ruby originated with Yukihiro "Matz" Matsumoto, who began sketching the language in Japan in 1993 out of dissatisfaction with the scripting languages then available, wanting something that felt more genuinely object-oriented than Perl while remaining practical for everyday text-processing and system tasks. He drew on a range of earlier languages for ideas, most notably Perl, Smalltalk, Eiffel, Ada, and Lisp, blending Perl's utility as a scripting tool with the object model of Smalltalk. The first public release went out in December 1995, and Matsumoto continued to guide the language's design for years afterward. Ruby's user base grew first within Japan, where it had an active community and documentation well before it was well known elsewhere. International adoption lagged until English-language material, including a freely available reference book, made the language accessible to a wider audience.

## Language design and characteristics

Ruby is dynamically typed, so variables carry no fixed type and type checking happens at run time rather than compile time. Its object model is pervasive: classes, modules, numbers, and even nil are objects, and behavior is invoked uniformly by sending messages to them. Blocks are one of the language's signature features, small chunks of code that can be passed to methods and are the mechanism behind Ruby's iterator-based approach to loops and collection processing. Blocks, together with the `Proc` and `lambda` constructs, give the language closures that capture their surrounding scope. Ruby also has an unusually open and flexible object model: classes can be reopened and modified after they are first defined, modules can be mixed into classes to share behavior without single-inheritance restrictions, and extensive metaprogramming facilities let code define methods, intercept message sends, and alter classes at run time. This combination is part of what made frameworks that generate behavior dynamically, rather than through boilerplate, practical in Ruby.

## Implementation and ecosystem

The reference implementation, generally known as Matz's Ruby Interpreter or CRuby, is the version most commonly distributed and used, and it has for some time compiled Ruby source to bytecode for an internal virtual machine before execution. A number of alternative implementations exist alongside it that aim for different goals, such as running on other managed runtimes or improving performance, targeting platforms like the Java Virtual Machine or providing embeddable interpreters for constrained environments. Around the language sits RubyGems, the standard packaging and distribution system that lets developers publish and install reusable libraries, known as gems, and that has become the conventional way Ruby projects declare and pull in their dependencies.

## Uses and influence

Ruby is used for general-purpose scripting and automation as well as for building larger applications, but its most consequential impact on adoption came through Ruby on Rails, a web application framework whose release in the mid-2000s introduced many developers outside Japan to the language and popularized conventions such as favoring sensible defaults over configuration. The success of Rails drove a marked increase in Ruby's international visibility and use for web development in the years that followed, even as the language continued to be used more broadly for scripting and tooling work outside the web context.

## Installation

### Debian

```sh
sudo apt update
sudo apt install ruby-full
```

### macOS

```sh
brew install ruby
```

## References

- [Wikipedia: Ruby (programming language)](https://en.wikipedia.org/wiki/Ruby_(programming_language))

Ruby experiments, from language exercises to gem trials and small applications.

## Layout

Files directly under this directory are single-topic exercises on language and
core library behavior, such as blocks, closures, and string handling.

### Cross-Language Exercises

The repository README defines the common [programming
exercises](../README.md#the-basics-directory) and [mathematical
exercises](../README.md#the-math-directory). The six shared mathematical
exercises are stored alongside older mathematical examples.

| Directory | Description |
| --- | --- |
| [`basics`](basics/) | Shared programming exercises implemented in Ruby. |
| [`math`](math/) | Shared mathematical exercises implemented in Ruby. |

### Web Frameworks and Applications

| Directory | Description |
| --- | --- |
| [`rails`](rails/) | Rails examples. |
| [`sinatra`](sinatra/) | Sinatra examples. |
| [`rack`](rack/) | Rack examples. |
| [`activerecord`](activerecord/) | Active Record examples. |

### Scraping and Feeds

| Directory | Description |
| --- | --- |
| [`anemone`](anemone/) | Anemone crawling examples. |
| [`cosmicrawler`](cosmicrawler/) | Cosmicrawler examples. |
| [`nokogiri`](nokogiri/) | Nokogiri parsing examples. |
| [`scraping`](scraping/) | Web scraping examples. |
| [`open-uri`](open-uri/) | OpenURI examples. |
| [`rss`](rss/) | RSS examples. |
| [`mixi2rss`](mixi2rss/) | Mixi-to-RSS examples. |

### External Service Clients

| Directory | Description |
| --- | --- |
| [`facebook`](facebook/) | Facebook integration examples. |
| [`github_twitter_bot`](github_twitter_bot/) | GitHub and Twitter bot examples. |
| [`streaming_api`](streaming_api/) | Streaming API examples. |
| [`tfav2httm`](tfav2httm/) | Examples in the tfav2httm collection. |
| [`sagawa`](sagawa/) | Sagawa service integration examples. |
| [`stock`](stock/) | Stock data examples. |

### Infrastructure and Daemons

| Directory | Description |
| --- | --- |
| [`aws`](aws/) | AWS integration examples. |
| [`bluemix`](bluemix/) | Bluemix integration examples. |
| [`hadoop`](hadoop/) | Hadoop integration examples. |
| [`fluentd`](fluentd/) | Fluentd examples. |
| [`eventmachine`](eventmachine/) | EventMachine examples. |
| [`daemon`](daemon/) | Daemon examples. |
| [`monitor`](monitor/) | Monitoring examples. |
| [`sysadmin`](sysadmin/) | System administration examples. |
| [`log`](log/) | Logging examples. |

### Data Stores and Serialization

| Directory | Description |
| --- | --- |
| [`mongo`](mongo/) | MongoDB examples. |
| [`redis`](redis/) | Redis examples. |
| [`cassandra`](cassandra/) | Cassandra examples. |
| [`csv`](csv/) | CSV examples. |
| [`json`](json/) | JSON examples. |
| [`xml`](xml/) | XML examples. |
| [`yaml`](yaml/) | YAML examples. |
| [`msgpack`](msgpack/) | MessagePack examples. |
| [`excel`](excel/) | Excel data examples. |

### Language Features and Numerical Arrays

| Directory | Description |
| --- | --- |
| [`enumerable`](enumerable/) | Enumerable examples. |
| [`lambda`](lambda/) | Lambda examples. |
| [`lazy`](lazy/) | Lazy evaluation examples. |
| [`unique-symbol`](unique-symbol/) | Unique symbol examples. |
| [`narray`](narray/) | Numerical array examples. |

### Text Processing and Machine Learning

| Directory | Description |
| --- | --- |
| [`MeCab`](MeCab/) | MeCab morphological analysis examples. |
| [`CaboCha`](CaboCha/) | CaboCha dependency parsing examples. |
| [`okura`](okura/) | Okura text processing examples. |
| [`text-mining`](text-mining/) | Text mining examples. |
| [`machine-learning`](machine-learning/) | Machine learning examples. |
| [`naivebayes`](naivebayes/) | Naive Bayes examples. |

### Mail

| Directory | Description |
| --- | --- |
| [`mail`](mail/) | Mail examples. |
| [`tmail`](tmail/) | TMail examples. |

### Testing Frameworks

| Directory | Description |
| --- | --- |
| [`rspec`](rspec/) | RSpec examples. |
| [`minitest`](minitest/) | Minitest examples. |

### Language Interoperability and Visualization

| Directory | Description |
| --- | --- |
| [`python`](python/) | Ruby and Python interoperability examples. |
| [`rsruby`](rsruby/) | Ruby and R interoperability examples. |
| [`graphviz`](graphviz/) | Graphviz examples. |

### Other Examples and Historical Material

| Directory | Description |
| --- | --- |
| [`automaticruby`](automaticruby/) | AutomaticRuby examples. |
| [`bugs`](bugs/) | Examples of bugs. |
| [`etc`](etc/) | Miscellaneous examples. |
| [`old`](old/) | Historical examples. |

## Notes

Snippets target whichever interpreter and gem versions were current when they were
written, so some no longer run as is. See the repository [README](../README.md) for
the sandbox policy.
