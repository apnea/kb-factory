---
concept: latent-space-embeddings
entity_type: claim
aliases: ["embeddings as points in latent space", "embeddings in latent space"]
sources: ["../corpus/Ontologies as Guardrails for Agents — Frank Coyle, UC Berkeley.md"]
confidence: high
created_at: 2026-12-02T18:50:31Z
---

# Latent Space Embeddings

## Definition

A latent space embedding is a dense numerical vector that represents a piece of content — a word, token, sentence, image, or concept — as a point in a high-dimensional continuous space called a latent space. "Latent" means the dimensions of this space are not designed by hand: they are learned during training, and they encode meaning implicitly as geometry. Items that are semantically related end up near each other; relationships between concepts become directions and distances in the space.

In the framing of Frank Coyle's talk "Ontologies as Guardrails for Agents," the latent space is the substrate of an LLM's "thinking." An LLM stores no facts — it is not a database — and its embedding numbers (Coyle cites 4,096, a figure that varies by model) are points in a latent space where the model "decides what you want." The model is a brain in a box: tokens in, tokens out, with all interpretation happening as vector geometry in between.

## How it works

The pipeline begins with tokenization: input text is split into tokens, and an embedding layer maps each token to a vector (often via a learned lookup table). From there, the transformer's layers repeatedly transform these vectors using attention, so that each token's representation absorbs context from its neighbors. The final hidden states feed a prediction head that outputs a probability distribution over the next token.

Key properties of the resulting space:

- **Similarity as proximity.** Cosine similarity and Euclidean distance between vectors serve as operational measures of semantic relatedness. This is what lets a model treat "hot dog" and "sandwich" as adjacent enough to be confusable — the classic definitional ambiguity Coyle uses to argue that ontology construction must start with agreed definitions.
- **Relationships as directions.** In static embedding models, analogies famously behave like vector arithmetic (king − man + woman ≈ queen), demonstrating that regularities of meaning settle into linear structure.
- **Probabilistic, not lookup-based.** Because the model computes distributions over points in this space rather than retrieving stored records, "hallucinations are not a flaw. They're part of the system." Generation samples plausible regions of the space, not verified facts — see [[llm-hallucination]] and [[llm-not-a-database]].
- **Dimensionality as compression.** Coyle's 4,096-dimension figure is a simplification — real models range from hundreds to tens of thousands of hidden dimensions — but the point stands: the model compresses the training distribution into a fixed-dimensional space, and everything the model "knows" lives there.

This matters concretely inside the [[agent-loop]]. The wrapper tokenizes the user's prompt, feeds it in alongside the list of available tools, and asks what to do — the wrapper has no idea what the user means; the mapping from prompt to intent happens entirely in the model's latent space. The model's tool choice and parameters are the output of that geometric reasoning. Since [[bohm-jacopini-theorem]] guarantees that handing the model control of sequence, conditionals, and loops gives it full computational power, whatever the latent space "decides" the user wants can then be executed arbitrarily — which is precisely why Coyle argues for validating tool inputs and outputs at the loop's steps.

## Variants

- **Static word embeddings.** Word2Vec, GloVe, and fastText assign one vector per token, independent of context. Simple, fast, and where the vector-arithmetic properties were first demonstrated, but a single vector must serve every sense of a word.
- **Contextual embeddings.** Transformer hidden states (BERT, GPT-family models), where a token's vector depends on its surrounding context. This is the representation an LLM actually manipulates, and the one Coyle is describing.
- **Sentence and document embeddings.** Pooled or encoder-produced vectors used for semantic search and retrieval-augmented generation, where whole passages are embedded for nearest-neighbor lookup.
- **Multimodal embeddings.** Shared latent spaces where text and images map to comparable points, enabling cross-modal similarity.
- **Embeddings as the "inside" of neurosymbolic AI.** In Coyle's architecture, latent-space reasoning is the probabilistic half of the combination he calls [[neurosymbolic-ai]] — "probabilistic reasoning on the inside, logical constraints on the outside" — with the logical half supplied by taxonomies, ontologies, and knowledge graphs, as discussed under [[ontology-construction]] and [[ontology-guardrails]].

## Trade-offs

- **No ground truth.** The space encodes statistical co-occurrence from training data, not verified facts. Proximity in latent space means "these things co-occur," not "this is true." This is the root cause Coyle identifies for hallucination being intrinsic to the system.
- **Geometry cannot enforce rules.** A representation where a tool call *looks* plausible will be generated even when it violates domain constraints — an agent can emit a perfectly valid tool call and still break the rules of the domain. Latent similarity is a poor substitute for logic, which is why [[ontology-guardrails]] slot between the steps of the agent loop.
- **Compression loss.** Squeezing meaning into a fixed number of dimensions discards information; rare facts, long-tail concepts, and precise distinctions blur into neighboring regions.
- **Context-dependence and drift.** Contextual vectors shift with phrasing, and the space reflects the biases and stale knowledge of the training corpus. Embeddings also serve as an attack surface: adversarial inputs can be crafted to land near a target region of the space.
- **Opacity.** Individual dimensions are not interpretable; the "4,096 numbers" carry meaning only collectively, so auditing why the model decided what you want requires inspection of the [[agent-loop]]'s observable inputs and outputs, not the vectors themselves.
- **The complementary cost.** Coyle's proposal — wrapping the probabilistic core in external constraints — accepts that latent-space reasoning stays ungrounded and pays the price of building and maintaining the logical layer on top. The old expert-systems approach failed to scale knowledge acquisition; Coyle's answer is to borrow existing schemata (schema.org, FOAF, SKOS) and keep the expertise in the organization that owns the processes.

## See also

- [[agent-loop]]
- [[bohm-jacopini-theorem]]
- [[llm-as-token-machine]]
- [[llm-hallucination]]
- [[llm-not-a-database]]
- [[neurosymbolic-ai]]
- [[ontology-construction]]
- [[ontology-guardrails]]