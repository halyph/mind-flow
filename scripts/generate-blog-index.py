#!/usr/bin/env python3
"""
Generates blog index files (README.md and docs/blog/index.md) by scanning all blog posts.

This script:
- Scans all markdown files in docs/blog/YYYY/ directories
- Extracts post titles from the first heading (# Title)
- Extracts dates from filenames (YYYY-MM-DD-title.md)
- Groups posts by year
- Generates two index files with reverse chronological ordering
"""

import glob
from collections import defaultdict

README_HEADER = """# mind<i>FLOW</i>

<img src="docs/assets/images/logo.svg" width="154" align="right"/>

[`linkedin`](https://www.linkedin.com/in/halyph/) · [`bookshelf`](docs/bookshelf.md) · [`tags`](docs/tags/index.md)               ⟨ [`rss`](https://halyph.github.io/feed.xml) ✧ [`atom`](https://halyph.github.io/feed.atom) ⟩

_Another attempt of blogging or personal knowledge base_
<br /><br /><br />
"""

MKDOCS_HEADER = """---
hide:
  - navigation
---

<div class="md-social" style="float: right; transform: scale(1.25); margin-top: 0.3em;"> <a href="/feed.xml" target="_blank" rel="noopener" title="RSS Feed" class="md-social__link"> <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 448 512"><!-- Font Awesome Free 7.1.0 by @fontawesome - https://fontawesome.com License - https://fontawesome.com/license/free (Icons: CC BY 4.0, Fonts: SIL OFL 1.1, Code: MIT License) Copyright 2025 Fonticons, Inc.--><path d="M64 32C28.7 32 0 60.7 0 96v320c0 35.3 28.7 64 64 64h320c35.3 0 64-28.7 64-64V96c0-35.3-28.7-64-64-64zm32 104c0-13.3 10.7-24 24-24 137 0 248 111 248 248 0 13.3-10.7 24-24 24s-24-10.7-24-24c0-110.5-89.5-200-200-200-13.3 0-24-10.7-24-24m0 96c0-13.3 10.7-24 24-24 83.9 0 152 68.1 152 152 0 13.3-10.7 24-24 24s-24-10.7-24-24c0-57.4-46.6-104-104-104-13.3 0-24-10.7-24-24m0 120a32 32 0 1 1 64 0 32 32 0 1 1-64 0"></path></svg> </a> <a href="/feed.atom" target="_blank" rel="noopener" title="Atom Feed" class="md-social__link"> <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 448 512"><!-- Font Awesome Free 7.1.0 by @fontawesome - https://fontawesome.com License - https://fontawesome.com/license/free (Icons: CC BY 4.0, Fonts: SIL OFL 1.1, Code: MIT License) Copyright 2025 Fonticons, Inc.--><path d="M0 64c0-17.7 14.3-32 32-32 229.8 0 416 186.2 416 416 0 17.7-14.3 32-32 32s-32-14.3-32-32C384 253.6 226.4 96 32 96 14.3 96 0 81.7 0 64m0 352a64 64 0 1 1 128 0 64 64 0 1 1-128 0m32-256c159.1 0 288 128.9 288 288 0 17.7-14.3 32-32 32s-32-14.3-32-32c0-123.7-100.3-224-224-224-17.7 0-32-14.3-32-32s14.3-32 32-32"></path></svg> </a> </div>

# Blog Posts

<div class="note inline end"> <p><img alt="mindFLOW" src="../assets/images/logo.svg" width="154"></p> </div>
"""

#-----------------------------------------------------------------------------------------

# Simple ugly script to generate README.md

year_format = 'YYYY'
date_format = 'YYYY-MM-DD'
README_INDEX_FILE = 'README.md'
MKDOCS_INDEX_FILE = 'docs/blog/index.md'
PREFIX = 'docs/blog/'

# Files to exclude from blog post index
EXCLUDE_FILES = ['index.md', 'tags.md']

def define_date_ranges():
    start = len(PREFIX) + len(year_format) + len('/')
    end = start + len(date_format)
    return (start, end)

date_start, date_end = define_date_ranges()

def read_line(file_name):
    with open(file_name) as f:
        first_line = f.readline()
        return first_line

def list_files():
    files = glob.glob(PREFIX + '**/*.md', recursive=True)
    return [f for f in files if '/' in f and not f.startswith('misc') and not any(f.endswith(excluded) for excluded in EXCLUDE_FILES)]

def extract_date(line):
    date =  line[date_start:date_end]
    year = date[:len(year_format)]
    return (date, year)

def write_index_to_file(file, keep_prefix = True):
    post_by_year = defaultdict(list)

    for file_name in list_files():
        title = read_line(file_name)[1:-1].strip() # remove leading `# ` and strip spaces
        date, year = extract_date(file_name)
        file_name_write = file_name if keep_prefix else file_name[len(PREFIX):]
        line = f"{date} - [{title}]({file_name_write})"
        post_by_year[year].append(line)

    for year in sorted(post_by_year.keys(), reverse = True):
        print(f"\n## {year} · {len(post_by_year[year])}\n", file=file)
        for year_line in sorted(post_by_year[year], reverse = True):
            print(f"- {year_line}", file=file)

def main():
    with open(README_INDEX_FILE, 'w') as f:
        f.write(README_HEADER)
        write_index_to_file(f)

    with open(MKDOCS_INDEX_FILE, 'w') as f:
        f.write(MKDOCS_HEADER)
        write_index_to_file(f, keep_prefix=False)

if __name__ == "__main__":
    main()