# Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley
# https://www.youtube.com/watch?v=438fSpJ-FjE
# ingested 2026-11-30 via summarize + opencode

Frank Coyle of UC Berkeley argues that an agent can emit a perfectly valid tool call and still violate the rules of a domain, so probabilistic LLMs need logical constraints wrapped around them. He names the combination neurosymbolic AI and describes it as *"probabilistic reasoning on the inside, logical constraints on the outside."* The talk locates the guardrail points inside the agent loop, then builds an ontology stack from taxonomy through knowledge graph to enforced rules.

## Two Lineages

Coyle opens at the 1983 West Coast Computer Faire, where the Intel 8080 and Motorola 6502 chips drew young hackers building boards, and Steve Wozniak and Steve Jobs showed the Apple II. Today's excitement targets what the chip gave us: AI and large language models. Two lineages converge. Agentic AI descends from John McCarthy, who defined the term artificial intelligence, and Marvin Minsky's Society of Mind. Ontologies run from Aristotle's theory of being, through Quine's bound-variable criterion, to Gruber's definition of an ontology as a formal specification of a shared conceptualization.

## Why LLMs Need Guardrails

An LLM stores no facts; it is not a database. Its 4,096 embedding numbers are points in a latent space where it decides what you want. *"Hallucinations are not a flaw. They're part of the system"* because the model is probabilistic. Coyle calls it a brain in a box, tokens in, tokens out.

The loop makes that brain powerful. Böhm (as heard: "Beam") and Jacopini proved that sequence, conditionals, and loops suffice for Turing computability, so handing the model control of loops gives it the power to compute anything computable. He quotes Boris Cherny that his job is to write loops, and cites Peter Steinberger of OpenClaw (as heard: "Open Law") on designing loops that prompt agents. People are concerned, he says, because humans are the ones using the loops.

## Inside the Agent Loop

Python code surrounds the model. A wrapper tokenizes the user's prompt, feeds it in with the list of available tools, and asks what to do, since the wrapper has no idea what the user means. The model returns a tool choice with parameters, the code runs it, the result feeds back, and the model words the reply.

Read the loop as a data flow, Coyle says, and the guardrails slot between its steps. The while loop keys on the model's stop reason: finished, out of tokens, or requesting a tool use. Unless it wants a tool, exit. Otherwise validate the shape of the input going into the tool, and after the tool runs, examine the output against the semantics of the task before returning it. Frontier models expose these points as hooks. Claude fires session start and end, user prompt submit, permission request, pre-tool use, and post-tool use events, so handlers attach without editing code, though the API shifts over time.

## From Taxonomy to Guardrails

Is a hot dog a sandwich? Coyle uses the question, and a barbecue story where missing hot dog buns nearly ended a marriage, to show that ontology building starts with agreed definitions. His ladder: first the taxonomy, agreeing on glossary terms and synonyms; then the ontology, classes and attributes that enable reasoning; then the knowledge graph, the actual facts of the domain; then guardrails enforcing constraints and rules.

## Jump Starting the Process

Borrow before you invent. schema.org defines orders and customers, FOAF models social networks, and SKOS (as heard: "SCOs") arranges concepts. This inverts the old expert-systems problem, which faded because it could not scale the expertise; here the expertise stays in the organization, which supplies rules for its own processes, working top down from an expert or bottom up from the terms customers use. His basketball analogy, the ontology pick and roll, says pick from established terms and roll to the hoop.

His Onto Explorer tool (as heard: "TO Explorer"), on his website Code Supreme AI, an homage to John Coltrane's A Love Supreme, takes a domain description or documents and returns relevant existing ontologies with descriptions and term counts, such as 12 related FOAF terms. The provenance ontology contributes three core ideas: entities, activities that generate them, and human or software agents that validate them.

## Building the Ontology

Define hierarchies, object-oriented style: a customer is a kind of person, an elite customer a kind of both. With RDFS, a relation such as orders gains a domain of customer and a range of product, so every order infers new triples for the knowledge graph. OWL adds transitive properties (Denver in Colorado, Colorado in the USA, so Denver in the USA), inverse properties (Anna orders a mug flips to ordered by), and functional properties, where owl:sameAs merges two names into one entity. Where an entity relationship diagram treats a relation as a bare link, a knowledge graph relation is itself an entity with properties, so creator, time, and source attach to orders, giving provenance for every relation.

## Constraint Tools

Pydantic validates well-formed data, catching errors such as a refund field that must match a regular expression. SHACL (as heard: "Shackle") checks the shape of JSON with minimum and maximum counts per field. SPARQL (as heard: "Sparkle") queries the relationships against the knowledge base. SWRL (as heard: "Swirl") encodes logical rules that define policy. Coyle also points to ODRL and PROV-O for policy, governance, and provenance. He closes with Sister Corita Kent's rule, popularized by John Cage: nothing is a mistake, there is no win and no fail, only make.

## People and Artifacts Referenced

- Frank Coyle (speaker): Onto Explorer web tool; Code Supreme AI website; University of California, Berkeley affiliation.
- John McCarthy: coined the term artificial intelligence; Lisp.
- Marvin Minsky: Society of Mind.
- Aristotle: theory of being; "All men by nature desire to know."
- Quine: criterion tying being to the value of a bound variable.
- Gruber: definition of ontology as a formal specification of a shared conceptualization.
- Böhm and Jacopini: proof that sequence, conditionals, and loops are Turing computable.
- Steve Wozniak and Steve Jobs: Apple II demonstration at the West Coast Computer Faire.
- Boris Cherny: quoted line, "my job is to write loops."
- Peter Steinberger: OpenClaw (as heard: "Open Law"); guidance on designing agent loops.
- Sister Corita Kent: the "no win and no fail, only make" rule.
- John Cage: popularized Corita Kent's rule.
- John Coltrane: A Love Supreme, the namesake homage behind Code Supreme AI.
