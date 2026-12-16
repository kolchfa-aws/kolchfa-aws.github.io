---
author_profile: false
permalink: /editing/
title: "Editing"
description: "Technical editing for OpenSearch: the OpenSearch Content Style Guide, documentation templates, and developer drafts and blog posts edited for accuracy, structure, and clarity."
keywords: "technical editing, style guide, documentation templates, content standards, developmental editing, line editing, editing examples, OpenSearch documentation"
layout: splash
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

## Editorial work

The following examples show text before and after my edits. Removed text is highlighted in red, and added text is highlighted in green.

### Fixing errors and adding missing explanations in a tutorial
_Developmental edit of a developer draft about the connector tool_

The draft contained copy-paste errors, including a sum of 2 + 3 = 10 and mismatched IDs, and lacked the explanations that users needed to understand the procedure. I fixed the errors, rewrote the introduction, and explained each step. Code blocks are replaced with their key lines, which show the incorrect sum, the missing connector ID, and the mismatched agent ID:

{% include before_after.html id="connector_steps" %}

[View all changes on GitHub](https://github.com/opensearch-project/documentation-website/pull/7384/commits/1bc04d10719367d39575220c5c673df89bcdfae6)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>

### Restructuring a dense explanation as numbered steps
_Line edit of an engineer's blog post about in-query fusion for hybrid search_

I split a two-stage process into numbered steps and stated the consequence more explicitly than it was stated in the draft:

{% include before_after.html id="cand_fusion_stages" %}

[View all changes on GitHub](https://github.com/opensearch-project/project-website/pull/4293/files/d75f534c4c0c10f58e1b38d34699713182d49bc6..d4b63472c7e79f49a997cdd7697714009660ab1d?diff=split)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>

### Replacing AI-generated phrasing with plain statements
_Line edit of a blog post about the OpenSearch Observability Stack_

The draft used patterns common in AI-generated text, such as bold for emphasis, the dramatic claim "We found it without guessing," and a closing sentence fragment. I rewrote the paragraph as plain statements addressed to the reader and used bold only for UI elements and service names. During this review, I also added 178 substitutions for colloquial phrases to the Vale rules, including "drops you into" and "lands you on" from this draft, so that the style check flags them automatically:

{% include before_after.html id="slop_root_cause" %}

[View all changes on GitHub](https://github.com/opensearch-project/project-website/pull/4168/files/b5966aea1e9b1db4785588196d439a8438d4e990..0d6afa87b318f09c98d25e23e1520c83f6728093?diff=split)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>

### Replacing a vague description with the actual mechanism
_Line edit of an engineer's blog post about optimized inference processors_

The draft said that the optimization "intelligently leverages previously ingested documents as a cache." I described the actual mechanism, which compares the source fields of the updated and existing documents:

{% include before_after.html id="cand_infer_cache" %}

[View all changes on GitHub](https://github.com/opensearch-project/project-website/pull/3771/files/367ce00ee83fd9abe59de98df485600b302f5415..abbf2fa80599098eb4c20bbe976089c1452a2d27?diff=split)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>

### Limiting an overstated claim
_Line edit of an engineer's blog post about disk-based vector search_

The draft claimed that FP16 quantization loses no accuracy. I limited the claim to the results that the team observed:

{% include before_after.html id="cand_disk_fp16" %}

[View all changes on GitHub](https://github.com/opensearch-project/project-website/pull/3616/files/eb80b37325fb5b66a94c23f6b1ef599a08b2ef1b..24b8ff1507ede57c29e33332aea9f113418c9c95?diff=split)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>

### Replacing an inaccurate label with a precise explanation
_Line edit of an engineer's blog post about anomaly detection_

The draft called an unlabeled anomaly a "misclassification." I explained that the anomaly is valid but unlabeled and connected the example to its graph:

{% include before_after.html id="cand_ad_label" %}

[View all changes on GitHub](https://github.com/opensearch-project/project-website/pull/3524/files/47a9139e5652340894512d29a967bf2c5df87c90..046143b4c2a0a82a453cf70eb9c5f6d6c746fd31?diff=split)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>

### Leading an introduction with the reason the evaluation matters
_Structural edit of an engineer's blog post about NVIDIA Nemotron embeddings_

The draft opened with a mention of a previous post. I opened with the reason the evaluation matters and moved the information about the previous post to the following paragraph:

{% include before_after.html id="nemotron_intro" %}

[View all changes on GitHub](https://github.com/opensearch-project/project-website/pull/4244/files/a3e7c55ca8be2b30374a20e97c473d7b7ebb6312..56c5b3a3f628e43802b9048a472c2519d7f00091?diff=split)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>
