---
concept: gherkin
entity_type: technique
aliases: ["Gherkin tests"]
sources: ["The Industry Is Catching Up The Only Way to Generate AI Code That Works.md"]
confidence: high
created_at: 2026-12-02T18:51:58Z
---

# Gherkin

## Definition

Gherkin is a plain-text, keyword-structured domain-specific language for writing **executable specifications**: behavior scenarios that read like natural language but can be parsed and run as automated tests. Each scenario states an acceptance criterion using a fixed grammar of keywords — `Feature`, `Scenario`, `Background`, `Given`, `When`, `Then`, `And`, `But` — plus data tables, doc strings, and `Scenario Outline`/`Examples` for repeated cases. Gherkin originated as the language of the Cucumber toolchain and is now supported across many platforms, making it the de facto notation of [[acceptance-test-driven-development]]: it is the "what" side of [[what-how-separation]], a machine-checkable statement of intended behavior that humans, CI systems, and AI coding agents can all read and execute.

## How it works

Specifications live in `.feature` files with a rigid, line-oriented syntax:

```gherkin
Feature: Refund processing
  Scenario: Refunding a paid order
    Given a paid order for $30
    When the customer requests a refund
    Then the order status becomes "refunded"
    And $30 is credited to the customer
```

The execution pipeline:

1. **Parse.** A Gherkin engine parses the file into a feature/scenario/step tree. Keywords are localizable (the grammar ships in dozens of human languages), but the structure is fixed.
2. **Bind.** Each step line is matched against *step definitions* — glue code (regular expressions or Cucumber Expressions bound to functions) that translates the plain-text step into calls against the system under test. A step with no matching definition fails at binding time.
3. **Run and report.** The tool executes each scenario's steps in order and reports pass/fail per scenario. A failing step aborts the scenario; the suite becomes a binary verdict on the specification.

Higher-level constructs include `Background` (shared preconditions), tags like `@regression` for filtering, `Rule` for grouping related scenarios, and `Scenario Outline` with an `Examples` table for data-driven repetition.

In a [[red-green-refactor]] workflow applied at the acceptance level, the cycle is: write a failing Gherkin scenario (red), implement code until it passes (green), refactor with the scenario as the safety net. Because the scenarios are structured, executable text, they serve as the verification gate for implementations produced by anyone — including AI agents, which can write, read, and run Gherkin without human interpretation. This is what makes Gherkin central to [[verification-instead-of-code-review]]: rather than eyeballing a diff, you execute the specification and trust the result. Gherkin's rise as the interface between spec-author and code-generator is a key part of the [[ai-coding-industry-convergence-on-atdd]].

## Variants

- **Cucumber family** — the original Ruby implementation plus ports: `cucumber-jvm` (Java), `cucumber-js` (JavaScript/TypeScript), and ports for Go, Rust, and other languages.
- **Other Gherkin-speaking engines** — Behat (PHP), behave and pytest-bdd (Python), SpecFlow and its community fork Reqnroll (.NET), JBehave (Java; historically the origin of the Given/When/Then narrative style popularized by Dan North).
- **Grammar variants** — localizations of the keywords, tool-specific step-matching syntaxes (regex vs. Cucumber Expressions vs. SpecFlow's bindings), and Gherkin v6's `Rule` keyword.
- **Non-Gherkin alternatives serving the same role** — Markdown-based specifications (Gauge), keyword-driven tables (Robot Framework), active documents (Concordion, FitNesse), or simply prose-style test names in ordinary xUnit suites ("Given a paid order, when refunded, then…"). These trade Gherkin's fixed grammar for more flexibility and less standardization.

## Trade-offs

- **Glue-code indirection.** Steps map to code, so there are two artifacts to maintain; step libraries accrete and become tangled, and duplication between the spec text and the automation is common.
- **Declarative discipline is a skill, not a property.** Gherkin does not by itself enforce [[what-how-separation]]: it is easy to write imperative "click the button, then check the table" steps that leak implementation details and become brittle.
- **Remaining ambiguity.** Structured natural language is less ambiguous than prose but not unambiguous; two readers can still disagree about a scenario's meaning.
- **Wrong altitude for fine-grained logic.** Gherkin is well suited to acceptance-level behavior but clumsy for algorithm- or class-level detail — it should be paired with [[unit-testing]] rather than used as the only net.
- **Specification theater.** Verbose feature files that nobody reads are a common failure mode; stakeholder readability is frequently aspirational.
- **Weak specs when AI writes the code.** Scenarios written after the fact to match whatever the model produced — or so loose that many wrong implementations satisfy them — provide false confidence. [[mutation-testing]] is the check: mutate the implementation and confirm the Gherkin suite catches it. Conversely, LLMs can hallucinate trivially-passing step definitions, so the value comes only from *executing* the suite, which is the core argument for [[verification-instead-of-code-review]] and for Gherkin as an [[executable-specification]] rather than a document.

## See also

- [[acceptance-test-driven-development]] — the process Gherkin most directly serves
- [[ai-coding-industry-convergence-on-atdd]] — why Gherkin's executable format matters for AI code generation
- [[executable-specification]] — the broader concept Gherkin instantiates
- [[mutation-testing]] — technique for validating that Gherkin suites actually constrain implementations
- [[red-green-refactor]] — the test-first cycle applied to Gherkin scenarios
- [[unit-testing]] — the finer-grained complement for logic-level verification
- [[verification-instead-of-code-review]] — executing Gherkin suites in place of reviewing diffs
- [[what-how-separation]] — Gherkin expresses the "what"; the system under test is the "how"