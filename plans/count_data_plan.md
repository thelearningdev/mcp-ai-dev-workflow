# Plan: Count occurrences of the word "data" on https://datatalks.club/

## Todo List
- [ ] Retrieve the webpage content using the existing `scrape_webpage` tool (via Jina AI summarizer).
- [ ] Use the `count_word_occurrences` tool to count how many times the word "data" appears (case‑insensitive, whole‑word match).
- [ ] Output the count to the console or return it from a helper script.
- [ ] (Optional) Wrap the steps in a small Python script `count_data_using_tools.py` for easy execution.

## Notes
- The `scrape_webpage` tool is defined in `code/homework/scrape_web.py` and returns markdown text.
- The `count_word_occurrences` tool is defined in `code/homework/main.py` and performs a case‑insensitive whole‑word regex count.
- Using these existing tools avoids direct HTTP fetching and leverages the FastMCP framework already present in the project.
