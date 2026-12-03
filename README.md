# Source Catalog Check

A small command-line validator for JSON catalogues that list the sources behind videos, articles, or other editorial work. It follows the data shape used by the Bibliothèque de sources project and can be run before publishing a catalogue or in CI.

## Quick start

Requires Python 3.9 or later and uses only the standard library.

```sh
python3 check_catalog.py examples/catalogue.json
python3 check_catalog.py path/to/catalogue.json
```

The catalogue is an array. Each entry has a title, category, image URL, short description, and a sources array. Each source has an author, title, type, description, and link. See the example for the exact keys. Additional fields are permitted.

The command reports problems with JSON paths, such as `$[0].sources[0].link`. It returns 0 when the file passes, 1 for structural errors, and 2 for unreadable files, invalid JSON, or incorrect command usage. URL checks are local and do not verify availability or the quality of a reference.

## Contributing

Open an issue or submit a pull request describing the expected behaviour. Use fictional fixtures when reporting data-format problems.

## License

MIT. See [LICENSE](LICENSE).
