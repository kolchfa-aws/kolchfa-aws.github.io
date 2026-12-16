---
author_profile: false
permalink: /content-strategy/
title: "Content strategy"
description: "Content strategy for OpenSearch documentation: information architecture, task-based restructuring, a getting started path, the vector search redesign, and choosing between blog posts and documentation."
keywords: "content strategy, information architecture, navigation design, getting started, content types, OpenSearch documentation"
layout: single
classes: toc-page
toc: true
toc_sticky: true
header:
  overlay_color: "#000"
  overlay_filter: "0.5"
  overlay_image: /assets/images/header/blue-pen-short.jpg
---

## Information architecture

The following projects organize the documentation based on user goals:

- **Task-based restructuring**: I restructured developer drafts for OpenSearch Dashboards based on user tasks:
  - In the Index Management documentation, I merged the separate API and Dashboards pages for nine tasks, such as creating aliases and reindexing data, into one page per task. 
    [View the GitHub PR](https://github.com/opensearch-project/documentation-website/pull/12923/commits/2fb1e79cea610b74d6e931027c83a4d648e3bcab)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i> | [Browse Index Management](https://docs.opensearch.org/latest/im-plugin/)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>
  - In the Visualize documentation, I replaced pages grouped by data dimension, such as "Building one-dimensional visualizations," with one page per visualization type. 
    [View the GitHub PR](https://github.com/opensearch-project/documentation-website/pull/12324/commits/b5b78238c0d3a014707a22bf8a1592094eaf11c4)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i> | [Browse Visualize](https://docs.opensearch.org/latest/dashboards/visualize/visualize-app/index/)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>
- **Getting started path**: I developed the **Getting started** section as a seven-step path from installation to analyzing a real dataset. 
    [Browse Getting Started](https://docs.opensearch.org/latest/getting-started/)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>

### Example: Vector search documentation redesign

This example shows a redesign of the vector search content information architecture.

The original vector-search-related documentation was scattered across unrelated sections, with the majority of content buried deep under **Search features**. As a result, relevant material was hard to find, and vector search was hard to learn.

{% include image_text_split.html
  image="/assets/images/case-studies/vs-nav-before-after.png"
  alt="Before and after navigation restructure"
  paragraph="To improve discoverability, usability, and user onboarding, I reorganized and expanded the vector search documentation:"
  list="
- Created a dedicated top-level [**Vector search**](https://docs.opensearch.org/docs/latest/vector-search/) section to consolidate all related content.
- Organized topics in a logical progression from beginner to advanced.
- Added a [**Getting started**](https://docs.opensearch.org/docs/latest/vector-search/getting-started/index/) section for new users.
- Included a mix of conceptual guides, step-by-step tutorials, and reference docs.
- Made task-based content, such as **Creating a vector index** and **Searching data**, easier to access.
- Cross-linked related topics and added “Next steps” guidance at the end of each page.
"
%}

The redesign improved clarity, reduced onboarding time for new users, and made the advanced capabilities of vector search more approachable. It also strengthened SEO by exposing key terms and common entry points.

[Browse vector search documentation](https://docs.opensearch.org/docs/latest/vector-search/)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>

## Content planning

The following example shows a content planning decision for a blog draft.

### Example: Choosing between a blog post and documentation

A 626-line blog draft about Amazon Nova multimodal embeddings had passed peer review, but it was a complete tutorial for a feature that had no documentation. Because readers look for task instructions in the documentation, I requested a documentation PR for the procedure. The procedure became a tested 809-line tutorial, and the blog post became a 105-line overview that links to the tutorial. During the review, I also found eight errors, including an incorrect minimum version and a query that was described as searching all modalities but didn't include audio.

[View the tutorial](https://docs.opensearch.org/latest/tutorials/vector-search/semantic-search/multimodal-search-nova/)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>
