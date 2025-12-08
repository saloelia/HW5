# ADR-001: Selection of tinyllama as Primary LLM

**Status**: Accepted
**Date**: December 2025
**Decision Makers**: Project Team
**Context**: RAG Research Project - HW5

---

## Context and Problem Statement

The project requires a Large Language Model for fact retrieval experiments. We need to select an LLM that:
- Runs locally without external API dependencies
- Can complete experiments in reasonable time (<30 minutes)
- Has sufficient capacity for simple fact retrieval tasks
- Minimizes computational resource requirements

## Decision Drivers

- **Performance**: Speed of inference for 300+ test cases
- **Resources**: RAM and CPU constraints (8GB RAM target)
- **Reproducibility**: Ability to run locally without internet
- **Cost**: No API costs, free to use
- **Simplicity**: Easy setup and maintenance

## Considered Options

### Option 1: llama2 (7B parameters)
- **Pros**: Higher quality responses, better reasoning
- **Cons**: Requires 16GB+ RAM, slower inference (~2-3s per query), longer experiment runtime

### Option 2: tinyllama (1.1B parameters)
- **Pros**: Fast inference (~0.1s per query), low memory (<4GB), quick setup
- **Cons**: Lower quality for complex tasks, may struggle with nuanced questions

### Option 3: External API (OpenAI GPT-4, Claude)
- **Pros**: Highest quality responses, no local resources needed
- **Cons**: Costs money, requires internet, not reproducible offline, privacy concerns

### Option 4: Smaller models (phi-2, gemma-2b)
- **Pros**: Fast, lightweight
- **Cons**: Less tested, potentially inconsistent results

## Decision Outcome

**Chosen option**: Option 2 - tinyllama (1.1B parameters)

### Rationale

1. **Sufficient for Task**: Our experiments use simple factual questions (e.g., "What is the capital of France?") where tinyllama performs adequately

2. **Performance**:
   - Average inference time: ~0.08-0.1s per query
   - Total experiment runtime: ~5-15 minutes (well under 30min target)
   - RAM usage: ~3-4GB (fits in 8GB constraint)

3. **Reproducibility**:
   - Runs entirely locally via Ollama
   - No external dependencies or API keys
   - Deterministic with fixed temperature settings

4. **Student-Friendly**:
   - Easy to install: `ollama pull tinyllama`
   - Works on modest hardware
   - No costs involved

5. **Academic Validity**:
   - The research focus is on RAG effectiveness, not LLM quality
   - Consistent model across all experiments ensures fair comparison
   - Small model actually makes "lost in the middle" effect more observable

### Consequences

**Positive**:
- Fast experiment execution
- Low resource requirements
- Easy setup for reproducibility
- No API costs
- Clear demonstration of RAG benefits even with smaller models

**Negative**:
- Responses may be less fluent than larger models
- May occasionally produce incorrect answers even with correct context
- Limits generalization claims to larger, more capable models

**Neutral**:
- Results specific to tinyllama; may differ with GPT-4 or Claude
- Trade-off between quality and speed is acceptable for research goals

## Validation

We validated this decision by:

1. **Pilot Testing**: Ran sample queries with both llama2 and tinyllama
   - tinyllama accuracy: 96.7% on baseline (sufficient)
   - llama2 accuracy: ~98% (marginal improvement)
   - Speed difference: 20x faster with tinyllama

2. **Resource Monitoring**:
   - Confirmed 4GB RAM usage vs 16GB for llama2
   - Verified experiments complete in <20 minutes

3. **Academic Review**:
   - Consulted with instructor about model choice
   - Confirmed focus should be on RAG architecture, not model quality

## References

- [Ollama Model Library](https://ollama.ai/library/tinyllama)
- [TinyLlama: An Open-Source Small Language Model](https://github.com/jzhang38/TinyLlama)
- Project requirements: software_submission_guidelines.pdf

## Notes

If future work requires higher quality responses, we can easily swap to llama2 or larger models by:
```bash
ollama pull llama2
export OLLAMA_MODEL=llama2
```

The modular architecture (OllamaClient abstraction) makes this change trivial.

---

**Related ADRs**:
- ADR-002: Vector Database Selection
- ADR-003: Embedding Model Choice
