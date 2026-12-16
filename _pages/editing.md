---
author_profile: false
permalink: /editing/
title: "Editing"
description: "Technical editing for OpenSearch: the OpenSearch Content Style Guide, documentation templates, and developer drafts and blog posts edited for accuracy, structure, and clarity."
keywords: "technical editing, style guide, documentation templates, content standards, developmental editing, line editing, editing examples, OpenSearch documentation"
layout: single
classes: toc-page
toc: true
toc_sticky: true
header:
  overlay_color: "#000"
  overlay_filter: "0.5"
  overlay_image: /assets/images/header/blue-pen-short.jpg
---

## Content standards

I created the style system for all OpenSearch content: 

- [OpenSearch Content Style Guide](https://style-guide.opensearch.org/): A searchable collection of content style guides. It includes guidance on voice and tone, grammar and word choice, text and Markdown formatting, API reference structure, terminology, UI text, and blog posts.
- Documentation templates, such as the [API page template](https://github.com/opensearch-project/documentation-website/blob/main/templates/API_TEMPLATE.md).
- [Vale style linting](https://github.com/opensearch-project/documentation-website/tree/main/.github/vale): A [custom vocabulary](https://github.com/opensearch-project/documentation-website/tree/main/.github/vale/styles/Vocab/OpenSearch) and a [library of rules](https://github.com/opensearch-project/documentation-website/tree/main/.github/vale/styles/OpenSearch) that flag issues such as incorrect heading capitalization, stacked headings, and acronyms that are not spelled out on first use.

---

## Editorial samples

The following examples show text before and after my edits. Removed text is highlighted in red, and added text is highlighted in green.

### Fixing errors and adding missing explanations in a tutorial
_Developmental edit of a developer draft about the connector tool_

The draft contained copy-paste errors, including a sum of 2 + 3 = 10 and mismatched IDs, and lacked the explanations that users needed to understand the procedure. I fixed the errors, rewrote the introduction, and explained each step. Code blocks are replaced with their key lines, which show the incorrect sum, the missing connector ID, and the mismatched agent ID:

{% include before_after.html id="connector_steps" %}

[View all changes on GitHub](https://github.com/opensearch-project/documentation-website/pull/7384/commits/1bc04d10719367d39575220c5c673df89bcdfae6)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>

### Replacing AI-generated phrasing with plain statements
_Line edit of a blog post about the OpenSearch Observability Stack_

The draft used patterns common in AI-generated text, such as bold for emphasis, the dramatic claim "We found it without guessing," and a closing sentence fragment. I rewrote the paragraph as plain statements addressed to the reader and used bold only for UI elements and service names. During this review, I also added 178 substitutions for colloquial phrases to the Vale rules, including "drops you into" and "lands you on" from this draft, so that the style check flags them automatically:

{% include before_after.html id="slop_root_cause" %}

[View all changes on GitHub](https://github.com/opensearch-project/project-website/pull/4168/files/b5966aea1e9b1db4785588196d439a8438d4e990..0d6afa87b318f09c98d25e23e1520c83f6728093?diff=split)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>

### Limiting an overstated claim
_Line edit of an engineer's blog post about disk-based vector search_

The draft claimed that FP16 quantization loses no accuracy. I limited the claim to the results that the team observed:

{% include before_after.html id="cand_disk_fp16" %}

[View all changes on GitHub](https://github.com/opensearch-project/project-website/pull/3616/files/eb80b37325fb5b66a94c23f6b1ef599a08b2ef1b..24b8ff1507ede57c29e33332aea9f113418c9c95?diff=split)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>

---

## Case study: Clarifying an expert blog post about vector search performance
_Developmental and line edit of an engineer's blog post about AVX-512 optimizations and the Intel SVS engine in the OpenSearch k-NN plugin_

The draft was accurate, and experts in vector search could follow it. However, it heavily relied on jargon and used different names for the same concept. Many sentences had unclear subjects or references, so readers who were new to the topic would not be able to understand the blog post as written.

[View the side-by-side comparison on GitHub](https://github.com/opensearch-project/project-website/pull/4298/files/ffb699a04a8321b985594c174d070a2186c9b242..7d870a0b289226ce6156d40a774a2f1b7430e8ab?diff=split){:target="_blank" rel="noopener"}<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>

### Questions a reader would ask

The following examples show questions that readers would have about the draft:

- **Unclear subject**: "On modern CPUs it can lose speed in two ways." What loses speed? Is "can" an ability or a risk? The revision names the subject: "two factors can affect the speed of these comparisons."
- **Unexplained claim**: "…introducing a distinct throughput-versus-recall trade-off." What is the trade-off? The revision states it: "BF16 can offer higher throughput than half-precision floating point (FP16), at some cost in recall."
- **Different names for the same change**: The draft introduced "first-class SIMD support" and then continued with "Kernel-level tuning is only half of this story." What does "first-class" mean? Is kernel-level tuning the same or part of first-class SIMD support? The revision uses "native SIMD support" and opens each paragraph with the problem that it solves.
- **Vague reference**: "The asymmetry reflects the architectural shift." The sentence followed a table. What's the asymmetry? The revision says "a more substantial improvement in throughput for FP16 vectors than for SQ vectors."

### Structure and flow

I made the following structural changes:

- **Introduction**: The introduction listed two performance problems, but the following paragraphs didn't clearly map to them. The revised introduction names both problems, states that the post describes solutions for both of them, and opens each of the next two paragraphs with the problem that it solves.
- **Level of detail**: The introduction described the work as "two pull requests," a process detail that readers don't need. The revision describes the two changes instead.
- **Result order**: The SVS results were discussed before the table appeared. I introduced the table first and moved the discussion to after the table.
- **Takeaways**: The "Practical takeaways" section mixed recommendations for specific use cases, general advice such as testing each configuration, and future work. The post had no call to action. I split the section into "Choosing a configuration" and "What's next?" The new section ends with a concrete action: review `sandbox/README.md` and then copy the test engine.
- **Benchmark setup**: Each benchmark now opens with the measurement goal and method, for example, "To measure the effect of native cosine scoring, we ran…" The dataset sizes and the configuration names HNSW-FP16 and SVS LeanVec are introduced before the tables use them.

### Headings and title

I rewrote the headings and the title:

- **Headings**: The headings are now parallel gerund phrases that name their subject, such as "Adding native SIMD support for cosine similarity" and "Comparing SVS and HNSW performance."
- **Title**: The title changed from "Faster Kernels and a New Sandbox: AVX-512 Optimizations and Intel SVS in OpenSearch k-NN" to "Faster vector search in OpenSearch: AVX-512 optimizations and the Intel SVS engine."

### Clarity

I replaced vague wording and fixed unclear sentence structure:

- **Vague references**: Words such as "callers," "paths," "the same cores," "the first half," "this," "which," and "packaged where" are replaced with precise references. For example, "Callers receive finished scores" became "The kernel returns final scores," "paths" became "the existing Faiss and NMSLIB JNI code," and "the same cores" became "existing cores."
- **Dangling modifiers**: I fixed two dangling modifiers: "Measured as throughput divided by…, SVS serves…" and "Adding…" next to "added."
- **Elliptical comparisons**: Comparisons now state what is compared. For example, "5.4x per GiB" became "5.4x the throughput per GiB of graph memory."
- **Metaphors**: Phrases such as "Both halves pull on the same thread," "opens the door to," and "treated as an afterthought" became technical statements.
- **Undefined terms**: Abbreviations such as SIMD, AVX-512, and HNSW are now spelled out on first use.

### Accuracy

I corrected or clarified the following statements:

- **Recall difference**: "0.76 points" didn't match the decimal recall values next to it, so I changed it to "0.0076."
- **Ambiguous comparison**: "Than both" was ambiguous, so I changed it to "the lowest variance."

### Word choice and consistency

I applied the style guide and kept the post consistent with past OpenSearch blog posts:

- **Colloquial phrasing**: I replaced phrasal verbs and phrases such as "go through," "halves," "hop," and "opt-in." 
- **Vague prepositions**: I replaced "with" with "using," "that," or "compared to."
- **Terminology**: I kept "packs" because it's an industry term.
- **Tense**: The benchmarking sections mixed past and present tense. The results discussion is now in present tense, and the setup description is in past tense.
