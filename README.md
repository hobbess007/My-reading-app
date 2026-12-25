# My Story Shelf

A reading app for kids: classic public domain picture books, a "Read to me" button on every page, and three questions at the end of each story.

- Plain HTML, CSS and JavaScript. `books/list.json` is the shelf, and each book is a folder in `books/`.
- `tools/spec/*.txt` holds each book's text, picture order and questions. `tools/build.py` turns them into the book folders (pictures, voice clips, sentence timings) and checks the text against the original.
- After any change, bump `VERSION` in `sw.js`.

Books, all public domain in the United States, from Project Gutenberg: The Tale of Peter Rabbit (1902), The Tale of Two Bad Mice (1904) and The Tale of Mr. Jeremy Fisher (1906) by Beatrix Potter; The Story of the Three Little Pigs, drawings by L. Leslie Brooke; The Little Red Hen by Florence White Williams (1918); Millions of Cats by Wanda Gág (1928).

Voice: Kokoro (Apache 2.0). Fonts: Andika and Caprasimo (SIL Open Font License).
