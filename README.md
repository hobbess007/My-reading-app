# My Story Shelf

A reading app for kids: classic public domain picture books, a "Read to me" button on every page, and three questions at the end of each story. Long books are split into chapters, each saved and read like a short book.

- Plain HTML, CSS and JavaScript. `books/list.json` is the shelf, and each book is a folder in `books/`.
- `tools/maps/*.txt` says which paragraphs and picture go on each page, plus the questions and any reworded lines. `tools/mapspec.py` turns that into `tools/spec/*.txt`, and `tools/build.py` turns those into the book folders (pictures, voice clips, sentence timings).
- After any change, bump `VERSION` in `sw.js`.

Books, all public domain in the United States, from Project Gutenberg:

- The Story of a Fierce Bad Rabbit, Beatrix Potter (1906)
- The Story of Miss Moppet, Beatrix Potter (1906)
- Johnny Crow's Garden, L. Leslie Brooke (1903)
- Johnny Crow's Party, L. Leslie Brooke (1907)
- The House That Jack Built, Randolph Caldecott (1878)
- The Three Jovial Huntsmen, Randolph Caldecott (1880)
- The Night Before Christmas, Clement C. Moore (1912)
- The Tale of Tom Kitten, Beatrix Potter (1907)
- Humpty Dumpty, W. W. Denslow (1903)
- The Tale of Mr. Jeremy Fisher, Beatrix Potter (1906)
- The Tale of Two Bad Mice, Beatrix Potter (1904)
- The Tale of Peter Rabbit, Beatrix Potter (1902)
- The Three Little Pigs, L. Leslie Brooke (1904)
- Millions of Cats, Wanda Gág (1928)
- The Tale of the Flopsy Bunnies, Beatrix Potter (1909)
- The Tale of Ginger and Pickles, Beatrix Potter (1909)
- The Tale of Benjamin Bunny, Beatrix Potter (1904)
- The Tale of Mrs. Tittlemouse, Beatrix Potter (1910)
- The Three Bears, L. Leslie Brooke (1905)
- The Tale of Squirrel Nutkin, Beatrix Potter (1903)
- The Tale of Jemima Puddle-Duck, Beatrix Potter (1908)
- The Tale of Mrs. Tiggy-Winkle, Beatrix Potter (1905)
- The Tale of Johnny Town-Mouse, Beatrix Potter (1918)
- The Little Red Hen, Florence White Williams (1918)
- Tom Thumb, L. Leslie Brooke (1905)
- The Tale of Timmy Tiptoes, Beatrix Potter (1911)
- The Little Small Red Hen and the Fox, John B. Gruelle (1917)
- The Golden Goose, L. Leslie Brooke (1905)
- Uncle Wiggily's Funny Auto, Howard R. Garis (1920)
- The Pied Piper of Hamelin, Robert Browning, pictures by Kate Greenaway (1888)
- The Tale of Samuel Whiskers, Beatrix Potter (1908)
- The Adventures of Uncle Wiggily, Howard R. Garis (1924)
- The Tailor of Gloucester, Beatrix Potter (1903)
- The Pie and the Patty-Pan, Beatrix Potter (1905)
- The Velveteen Rabbit, Margery Williams, pictures by William Nicholson (1922)
- The Dinky Ducklings, Lang Campbell (1928)
- The Tale of Mr. Tod, Beatrix Potter (1912)
- The Wonderful Wizard of Oz, L. Frank Baum, pictures by W. W. Denslow (1900), in 24 chapters: `books/oz-01` to `books/oz-24`

A few lines are reworded to be gentler or to drop words that are offensive today. In Fierce Bad Rabbit the gun is now a net, in the words and in five pictures (`tools/net.py`). In the Wizard of Oz the axe, wolf, crow, bee, wildcat and spider scenes are gentler (see the `rep` and `sub` lines in `tools/maps/oz.txt`).

Voice: Kokoro (Apache 2.0). Fonts: Andika and Caprasimo (SIL Open Font License).
