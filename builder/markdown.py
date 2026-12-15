"""Convert Markdown to HTML."""

from markdown_it import MarkdownIt
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import PhpLexer, get_lexer_by_name
from pygments.util import ClassNotFound


def highlight_code(code, language, _):
    try:
        # the examples often have no opening tag
        lexer = PhpLexer(startinline='<?php' not in code) if language == 'php' else get_lexer_by_name(language)
    except ClassNotFound:
        return ''  # no highlighting
    return highlight(code, lexer, HtmlFormatter(nowrap=True))


render = (MarkdownIt('commonmark', {'html': True, 'linkify': True, 'highlight': highlight_code})
          .enable(['table', 'strikethrough', 'linkify'])).render
