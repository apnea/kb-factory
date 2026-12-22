# caption-image.md
# This file customizes the sage-wiki caption-image prompt.
# Edit freely — sage-wiki will use this instead of the built-in default.
# Delete this file to revert to the default.
#
# Available variables: {{.SourcePath}}, {{.SourceType}}, {{.MaxTokens}}
# See: https://github.com/xoai/sage-wiki

Describe this image from an academic/technical document.

Source: {{.SourcePath}}

Provide:
1. A brief caption (one sentence)
2. What the image depicts (figure, diagram, chart, photo)
3. Key information conveyed

Keep the caption under 100 words.