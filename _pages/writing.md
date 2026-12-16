---
author_profile: false
permalink: /writing/
redirect_from:
  - /portfolio/
  - /case-studies/
title: "Technical writing"
description: "Explore my technical writing portfolio featuring API documentation, SDK guides, tutorials, and code samples for OpenSearch, AWS, and open-source projects."
keywords: "technical writing portfolio, API documentation, SDK documentation, tutorials, code samples, OpenSearch documentation, technical writer examples"
layout: splash
header:
  overlay_color: "#000"
  overlay_filter: "0.5"
  overlay_image: /assets/images/header/blue-pen-short.jpg
card_row1:
  - title: "API documentation"
    excerpt: "**Force Merge API**: This complex API required explaining the underlying technical concepts and guiding users through critical decisions."
    url: "https://docs.opensearch.org/docs/latest/api-reference/index-apis/force-merge/"
    icon: /assets/images/portfolio/logos/api.png
  - title: "SDK documentation"
    excerpt: "**OpenSearch SDK for Java**: End-to-end SDK documentation for developers, created using Jekyll and hosted on GitHub Pages."
    url: "https://opensearch-project.github.io/opensearch-sdk-java/DESIGN.html"
    icon: /assets/images/portfolio/logos/sdk.png
  - title: "Code samples"
    excerpt: "**Low-level .NET client**: Explains complex technical concepts through meticulously designed, practical code samples."
    url: "https://docs.opensearch.org/docs/latest/clients/OpenSearch-dot-net/"
    icon: /assets/images/portfolio/logos/code-samples.png
card_row2:
  - title: "Explanation"
    excerpt: "**Intro to OpenSearch**: Aimed at new users getting started with the product, providing an overview and related concepts."
    url: "https://docs.opensearch.org/docs/latest/getting-started/intro/"
    icon: /assets/images/portfolio/logos/explanation.png
  - title: "Tutorial"
    excerpt: "**Getting started with semantic and hybrid search**: Provides beginner and advanced workflows in one tutorial and showcases AI search types."
    url: "https://docs.opensearch.org/docs/latest/tutorials/vector-search/neural-search-tutorial/"
    icon: /assets/images/portfolio/logos/tutorials.png
  - title: "Reference"
    excerpt: "**Dashboards Query Language**: A complete reference of a query language, reverse-engineered from code."
    url: "https://docs.opensearch.org/docs/latest/dashboards/dql/"
    icon: /assets/images/portfolio/logos/reference.png
card_row:
  - title: "Technical blog"
    icon: /assets/images/portfolio/logos/blogs.png
    excerpt: "**Snapshot Management blog**: A new feature introduction written in a friendly, conversational tone."
    url: "https://opensearch.org/blog/snapshot-management/"
  - title: "UI navigation instructions"
    excerpt: "**Using maps**: Uses screenshots and step-by-step instructions to present using maps in OpenSearch Dashboards."
    url: "https://docs.opensearch.org/latest/dashboards/visualize/visualize-app/maps/"
    icon: /assets/images/portfolio/logos/ui-instructions.png
  - title: "UI copy"
    excerpt: "**Index template creation page**: Action-oriented UI copy for the index creation workflow in OpenSearch Dashboards with contextual explanations."
    url: "https://playground.opensearch.org/app/opensearch_index_management_dashboards#/create-template"
    icon: /assets/images/portfolio/logos/ui-copy.png
scroll_images:
  - url: /assets/images/case-studies/wa-before.png
    alt: Screenshot of the original weighted average aggregation documentation before improvements
    caption: "Before"
    link: https://docs.opensearch.org/docs/2.18/aggregations/metric/weighted-avg/
  - url: /assets/images/case-studies/wa-after-2.png
    alt: Screenshot of the updated weighted average aggregation documentation with improvements applied
    caption: "After"
    link: https://docs.opensearch.org/docs/latest/aggregations/metric/weighted-avg/

scroll_images2:
  - url: /assets/images/case-studies/guardrails-before.png
    alt: Screenshot of the initial draft of the guardrails documentation before editing
    caption: "Initial draft"
    link: https://github.com/opensearch-project/documentation-website/pull/6750/commits/faea53e5557539851eeedaa9c8da142d37ad66fa
  - url: /assets/images/case-studies/guardrails-rendered-after.png
    alt: Screenshot of the final version of the guardrails documentation after editing and publishing
    caption: "Final draft"
    link: https://github.com/opensearch-project/documentation-website/pull/6750/files#diff-10e039bf0cf35259401a322a99ad8fa61bff3789c41c50efe5604de93c9bf185
    caption2: "Final documentation"
    link2: https://docs.opensearch.org/docs/2.13/ml-commons-plugin/remote-models/guardrails/
---

## Documentation samples

{% include card_row.html card_row=page.card_row1 %}

{% include card_row.html card_row=page.card_row2 %}

{% include card_row.html card_row=page.card_row %}

---

## Case studies

### Clarifying and enriching technical content

In this example, I refactored the content to improve accuracy, clarity, and usability. The revised version introduces a more user-friendly structure, adds explanations, and provides illustrative, comprehensive examples that help users understand the feature.

{% include scrollable_image.html images=page.scroll_images synced_scroll=true %}

### Transforming technical drafts into user-focused documentation

In this example, I created documentation from a developer's draft. The initial draft for model guardrails contained only a minimal API update. I edited the draft for clarity and added an introduction explaining the functionality, prerequisites, complete setup instructions, and explanations. The final version guides users through the entire process, from initial setup to verification, transforming a limited feature description into a complete guide.

{% include scrollable_image.html images=page.scroll_images2 synced_scroll=false %}
