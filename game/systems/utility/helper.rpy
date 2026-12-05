init -10 python:
    import textwrap

    def safe_dict_get(mapping, key, default=None):
        if not isinstance(mapping, dict):
            return default
        return mapping.get(key, default)

    def unique_append(items, value):
        if value not in items:
            items.append(value)
        return items

    def paginate_dialogue_text(text, line_width=88, lines_per_page=4):
        paragraphs = text.replace("{p}", "\n").splitlines()
        lines = []

        for paragraph in paragraphs:
            paragraph = paragraph.strip()
            if not paragraph:
                continue
            lines.extend(textwrap.wrap(
                paragraph,
                width=line_width,
                break_long_words=True,
                break_on_hyphens=False,
            ))

        if not lines:
            return [""]

        pages = []
        for start in range(0, len(lines), lines_per_page):
            pages.append("\n".join(lines[start:start + lines_per_page]))
        return pages
