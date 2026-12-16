---
author_profile: false
permalink: /engineering/
title: "Documentation engineering"
description: "Documentation engineering for OpenSearch: AI agents and skills for review, testing, and releases; search indexing and site search; and CI workflows for style checks and PR labeling."
keywords: "documentation engineering, docs-as-code, AI agents, agent skills, AI writing tools, SEO, docs site search, Jekyll, CI, GitHub Actions, Vale, OpenSearch documentation"
layout: single
classes: toc-page
toc: true
toc_sticky: true
header:
  overlay_color: "#000"
  overlay_filter: "0.5"
  overlay_image: /assets/images/header/blue-pen-short.jpg
---

## AI workflows

I built skills and agents that automate repeatable work and improve draft quality:

- **Style guide as agent rules**: Agents use the [OpenSearch Content Style Guide](https://style-guide.opensearch.org/), so their drafts follow the style guidelines.
- **Skills**: Editorial skills, such as voice and tone, word choice, lists, and UI text; testing skills that run API examples against a running cluster and validate code examples.
- **Agents**: Dedicated agents that fix links, triage PRs, and create documentation releases.
- **Automatic documentation updates**: An AI workflow that compares the source code to the reference documentation at each release and updates the documentation with new settings, changed defaults, and new or removed components. 

---

## Frontend development

My frontend work on the documentation site includes the following projects:

- **Site redesign**: I redesigned the documentation site, including the section tabs, navigation, search results page, and page actions for viewing a page as Markdown or opening an issue.
  [View the PR](https://github.com/opensearch-project/documentation-website/pull/13590)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>
- **Site code**: I wrote [custom JavaScript](https://github.com/opensearch-project/documentation-website/tree/main/assets/js) for the site's interactive features, including the page feedback panel, the **Copy as cURL** button, dark mode, tabbed code examples in multiple languages, and the version selector. 

---

## CI and automation

I developed CI scripts, including the following:

- **Style check**: A Vale check runs on every PR and flags style, terminology, and AI writing patterns. For more information, see [Content standards](/editing/#content-standards).
- **PR labeling**: GitHub workflows apply default labels to new PRs, including PRs from forks, so that each PR enters the review queue.
  [View the PR](https://github.com/opensearch-project/documentation-website/pull/12301)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>

---

## SEO

I optimize the documentation for search engines, site search, and AI assistants:

- **Search engine indexing**: I monitor search engine indexing of the documentation and fix the issues that send readers to outdated pages. For example, when I consolidated indexing on the latest version, the number of indexed pages decreased from more than 20,000 to about 2,200, and the average Google position of the search results rose from 18.6 to 9.9.
  [View the PR](https://github.com/opensearch-project/documentation-website/pull/12326)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>
- **Search relevance tuning**: I rewrote the site search indexer and results page so that search lists the most relevant pages first, each with a descriptive title and its location in the documentation.
  [View the PR](https://github.com/opensearch-project/documentation-website/pull/12930)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>
- **Page metadata**: I built Jekyll plugins to generate each page's title and description, set the structured data type, and remove stale dates, so search engines and AI assistants summarize each page accurately.
  [View the PR](https://github.com/opensearch-project/documentation-website/pull/12821)<i class="fas fa-arrow-up-right-from-square external-link-icon" aria-hidden="true"></i>
