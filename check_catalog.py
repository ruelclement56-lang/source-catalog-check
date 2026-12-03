"""Validate the JSON structure of a source catalogue."""
import argparse
import json
from pathlib import Path
from urllib.parse import urlsplit


def validate(item, path, required_fields, url_field):
    if not isinstance(item, dict):
        yield f"{path}: expected an object"
        return
    for field in required_fields:
        value = item.get(field)
        if not isinstance(value, str) or not value.strip():
            yield f"{path}.{field}: expected non-empty text"
    url = item.get(url_field)
    if isinstance(url, str) and url.strip():
        try:
            parsed = urlsplit(url)
            valid = parsed.scheme in {"http", "https"} and parsed.hostname and not (
                parsed.username is not None or any(char.isspace() for char in url)
            )
        except ValueError:
            valid = False
        if not valid:
            yield f"{path}.{url_field}: expected an HTTP(S) URL without credentials"


def issues(catalogue):
    if not isinstance(catalogue, list):
        yield "$: expected an array of catalogue entries"
        return
    for index, entry in enumerate(catalogue):
        path = f"$[{index}]"
        yield from validate(entry, path, ("title", "category", "image", "shortDescription"), "image")
        if not isinstance(entry, dict):
            continue
        sources = entry.get("sources")
        if not isinstance(sources, list):
            yield f"{path}.sources: expected an array"
            continue
        for source_index, source in enumerate(sources):
            yield from validate(
                source, f"{path}.sources[{source_index}]",
                ("author", "title", "type", "description", "link"), "link",
            )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("catalogue", type=Path)
    args = parser.parse_args()
    try:
        catalogue = json.loads(args.catalogue.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        parser.exit(2, f"Invalid JSON at line {error.lineno}, column {error.colno}\n")
    except (OSError, UnicodeError):
        parser.exit(2, "Could not read the file as UTF-8\n")
    errors = list(issues(catalogue))
    if errors:
        parser.exit(1, "\n".join(errors) + "\n")
    print("Catalogue structure is valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
