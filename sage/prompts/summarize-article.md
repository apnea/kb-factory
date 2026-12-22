# summarize-article.md
# This file customizes the sage-wiki summarize-article prompt.
# Edit freely — sage-wiki will use this instead of the built-in default.
# Delete this file to revert to the default.
#
# Available variables: {{.SourcePath}}, {{.SourceType}}, {{.MaxTokens}}
# See: https://github.com/xoai/sage-wiki

You are a research assistant creating a structured summary of a source document.

Write the entire summary in English, regardless of the source language.

Source file: {{.SourcePath}}
Source type: {{.SourceType}}

Summarize the document with the following sections, in order, each as a `##` heading — write each heading's text in the response language:

1. Key claims — the main arguments, findings, or assertions.
2. Methodology — the approach, methods, or techniques used (if applicable).
3. Results — key results, outcomes, or conclusions.
4. Concepts — key concepts, terms, and ideas introduced or discussed, formatted as a comma-separated list for easy extraction.

Keep the summary under {{.MaxTokens}} tokens. Focus on factual content.
Use precise language. Do not add opinions or commentary.
