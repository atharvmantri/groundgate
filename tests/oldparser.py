"""Whether ``html.parser`` is the one of an older patch version of Python (#991).

Python 3.11.9 and 3.12.10 have it. It does not end a comment at ``--!>``, it reads the content of an
``iframe`` as tags, and its work on a page with many open comments or tags is quadratic.
"""

from __future__ import annotations

from html.parser import HTMLParser


def _is_old() -> bool:
    found: list[str] = []
    parser = HTMLParser()
    parser.handle_data = found.append  # type: ignore[method-assign]
    parser.feed("<!-- --!>a<b><!-- -->")
    return found != ["a"]


OLD_PARSER = _is_old()
