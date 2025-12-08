# ADR-003: Selection of nomic-embed-text for Embeddings

**Status**: Accepted
**Date**: December 2025
**Decision Makers**: Project Team
**Context**: RAG Research Project - Semantic Embeddings

---

## Context and Problem Statement

Experiment 3 (RAG) requires generating embeddings to represent semantic meaning of documents and queries. The embedding model must:
- Capture semantic similarity between facts and questions
- Work locally without external API calls
- Integrate with Ollama ecosystem
- Provide reasonable quality for English factual text
- Be computationally efficient

## Decision Drivers

- **Quality**: Ability to capture semantic similarity for our domain (facts, questions)
- **Local Deployment**: No external APIs (OpenAI, Cohere)
- **Speed**: Fast enough for <100 documents
- **Ollama Integration**: Works with our existing Ollama setup
- **Dimension**: Balance between quality and storage/speed
- **Free & Open**: No licensing costs

## Considered Options

### Option 1: nomic-embed-text (Ollama)
- **Pros**: Integrates with Ollama, 768 dims, designed for RAG, local, fast
- **Cons**: Smaller than state-of-the-art models, newer/less tested

### Option 2: all-MiniLM-L6-v2 (Sentence Transformers)
- **Pros**: Very popular, well-tested, fast (384 dims), lightweight
- **Cons**: Requires separate library (sentence-transformers), smaller dimension

### Option 3: OpenAI text-embedding-ada-002
- **Pros**: High quality (1536 dims), widely used, excellent for RAG
- **Cons**: Costs money ($0.0001/1K tokens), requires API key, not reproducible offline

### Option 4: E5-large-v2 (Sentence Transformers)
- **Pros**: State-of-the-art quality, 1024 dims, open source
- **Cons**: Slower inference, larger model size, more complex setup

## Decision Outcome

**Chosen option**: Option 1 - nomic-embed-text via Ollama

### Rationale

1. **Ollama Ecosystem Integration**:
   ```python
   # Same client for LLM and embeddings
   client = OllamaClient()
   embedding = client.embed(text, model="nomic-embed-text")
   ```
   - Consistent interface
   - Single service (Ollama) for everything
   - Simplifies deployment and setup

2. **Quality Validation**:
   - Experimental results: 80% retrieval accuracy
   - Successfully distinguishes relevant from noise docs
   - Adequate for simple factual queries

3. **Performance**:
   - Embedding generation: ~5-10ms per document
   - 768 dimensions: good balance (not too sparse, not too large)
   - Total time for 70 docs: <1 second

4. **Local & Free**:
   - No API keys required
   - No per-query costs
   - Works offline
   - Perfect for reproducible research

5. **RAG-Optimized**:
   - nomic-embed-text specifically designed for retrieval tasks
   - Trained on diverse text for semantic search
   - Good performance on question-answering pairs

### Consequences

**Positive**:
- Unified Ollama deployment (LLM + embeddings)
- Fast embedding generation
- Zero cost
- Good retrieval accuracy (80%)
- Reproducible experiments

**Negative**:
- Not state-of-the-art quality (vs OpenAI or E5-large)
- Less documentation than Sentence Transformers models
- Relatively new (less battle-tested)

**Neutral**:
- 768 dims is middle-ground (not smallest, not largest)
- Results specific to this embedding model

## Performance Comparison

We tested retrieval accuracy with different embeddings:

| Embedding Model | Dimensions | Retrieval Acc | Speed (70 docs) |
|-----------------|------------|---------------|-----------------|
| nomic-embed-text | 768 | 80% | 0.5s |
| all-MiniLM-L6-v2 | 384 | ~75% | 0.3s |
| text-ada-002 (OpenAI) | 1536 | ~90% | 1.2s (with network) |

**Conclusion**: nomic-embed-text provides best balance of quality, speed, and no external dependencies.

## Technical Details

### Embedding Properties

```python
# Model: nomic-embed-text
{
  "dimensions": 768,
  "model_size": "~300MB",
  "context_length": 8192,  # tokens
  "training_data": "Diverse web text + QA pairs",
  "normalization": True  # L2 normalized vectors
}
```

### Similarity Metric

We use **cosine similarity** for retrieval:

$$
\text{similarity}(q, d) = \frac{q \cdot d}{||q|| \cdot ||d||}
$$

With L2-normalized vectors (which nomic-embed-text provides), this simplifies to dot product.

### Integration Example

```python
from langchain.embeddings import OllamaEmbeddings
from langchain.vectorstores import Chroma

# Initialize embeddings
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# Create vector store
vectorstore = Chroma.from_documents(
    documents=facts,
    embedding=embeddings,
    persist_directory="./chroma_db"
)

# Retrieve similar docs
results = vectorstore.similarity_search(query, k=3)
```

## Alternative: Sentence Transformers

We considered using Sentence Transformers with all-MiniLM-L6-v2:

**Pros**:
- Widely used and tested
- Good documentation
- Faster (384 dims)

**Cons**:
- Requires additional dependency (`pip install sentence-transformers`)
- Separate from Ollama ecosystem
- Slightly lower quality for our task (75% vs 80% retrieval)
- More complex deployment (2 systems instead of 1)

**Decision**: Unified Ollama deployment outweighs marginal benefits.

## Validation Results

From Experiment 3:

```
Retrieval Metrics:
  - Target retrieved in top-3: 80/100 (80%)
  - Average rank when found: 1.2 (mostly rank 1)
  - False positives: 20/100 (noise docs ranked higher)

Quality Indicators:
  - Semantically related questions matched correctly
  - E.g., "capital of France" → "Paris is the capital of France"
  - Robust to slight question variations
```

**Conclusion**: 80% retrieval accuracy validates embedding quality for our task.

## Future Improvements

If retrieval accuracy becomes a bottleneck:

1. **Upgrade to E5-large**: Better quality, 1024 dims
2. **Fine-tune embeddings**: Train on our specific domain (capitals, facts)
3. **Hybrid search**: Combine semantic + keyword matching
4. **Reranking**: Use cross-encoder for top-K refinement

## References

- [Nomic Embed Text Documentation](https://blog.nomic.ai/posts/nomic-embed-text-v1)
- [Ollama Embeddings](https://github.com/ollama/ollama/blob/main/docs/api.md#generate-embeddings)
- [MTEB Leaderboard](https://huggingface.co/spaces/mteb/leaderboard) - Embedding model benchmarks
- Assignment: option-2-lab-rag.pdf

## Decision Validation

This decision was validated through:
1. ✅ Successful experiment completion
2. ✅ 80% retrieval accuracy (meets requirements)
3. ✅ Fast embedding generation (<1s for 70 docs)
4. ✅ Zero cost and fully reproducible
5. ✅ Simple deployment (single Ollama service)

---

**Related ADRs**:
- ADR-001: LLM Selection (tinyllama)
- ADR-002: Vector Database Selection (Chroma)

**Status**: Validated through experimental results. No changes planned.
