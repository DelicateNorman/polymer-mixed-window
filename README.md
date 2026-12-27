# Can a mixed pulling window disappear and return?

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers, 50% each including equal supervision and computing resources.

[21-page analysis](proof.pdf) · [Text](proof.md) · [Evidence and limits](log.md) · [64 selected development records](development.jsonl)

We propose a question for a tethered square-lattice polymer pulled normally at an interior monomer. Can the set of wall attractions admitting a mixed force interval be disconnected at a fixed pulling location? It is unresolved here. [Bradly and coauthors](https://arxiv.org/abs/1905.02489v3) previously asked about persistence near the critical point.

* §§3–11: a proposed exact thermodynamic formula and a separate shorter proof of the test for a mixed window.
* §§12–17: a sufficient condition for disconnection, using the connective constant μ. **No new bound on μ is proved.**
* §§18–20: explicit no-window ranges and a unique onset away from criticality at pulling fraction 7/16.

## Reproduction

Run in a fresh checkout with Python 3.12 (standard library) and a C++17 compiler. The first command pair builds and runs the direct enumeration and the conditional comparisons. The next three commands independently check the data by counting all bridges. The last checks the separate 7/16 ranges.

~~~sh
g++ -std=c++17 -O3 bridges.cpp -o bridges
python3 -B certify.py ./bridges
g++ -std=c++17 -O3 all.cpp -o all
./all > all.txt
python3 -B checks.py all.txt
python3 -B range716.py
~~~

[certify.py](certify.py) calls the supplied [enumerator](bridges.cpp) at length 22 and compares its output to [bridges.txt](bridges.txt). It uses rational renewal sums and entrywise integer matrix inequalities, not floating eigenvalues. [checks.py](checks.py) compares with [all.cpp](all.cpp) and tests word membership and rejection cases. [range716.py](range716.py) uses integer square roots for outward enclosures. Its tighter range uses the published bounds in §21.

Success certifies finite inequalities subject to the arguments in the note. In particular, the two hypothetical intervals used for μ are not verified by the scripts. Expert review is needed for the thermodynamic arguments.

Build the PDF with Pandoc, pdflatex, [layout.tex](layout.tex) as header, A4 paper, 1.15 inch margins and 12 pt newtxtext. OpenAI Codex (gpt-6.3-astra xhigh) assisted with the literature, mathematics, implementation, checks and writing.

Original text and data [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); code [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0).
