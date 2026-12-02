# licenses

The license texts a new project can get. Only in the template: the post-generation hook copies the chosen one to `LICENSE`, and removes this folder.

The texts come from [choosealicense.com](https://choosealicense.com). The names are [SPDX ids](https://spdx.org/licenses/), which PyPI and GitHub understand.

| File | License | Kind |
|------|---------|------|
| `MIT.txt` | MIT | Permissive |
| `Apache-2.0.txt` | Apache License 2.0 | Permissive, with a patent grant |
| `BSD-3-Clause.txt` | BSD 3-Clause | Permissive |
| `MPL-2.0.txt` | Mozilla Public License 2.0 | Weak copyleft, file by file |
| `GPL-3.0-or-later.txt` | GNU General Public License 3.0 or later | Strong copyleft |
| `EUPL-1.2.txt` | European Union Public Licence 1.2 | Strong copyleft, EU law |
| `Proprietary.txt` | All rights reserved | Not open source |

## Which one?

| If you want | Pick |
|-------------|------|
| As many people and companies as possible to use it, with no strings | MIT |
| The same, and protection if someone claims a patent on it | Apache-2.0 |
| Your own files to stay open, while others can use them in closed products | MPL-2.0 |
| Everything built on it and shared to stay open too | GPL-3.0-or-later |
| The same, for public sector code in Sweden or the EU | EUPL-1.2 |
| Nobody else to use it. Internal tools | Proprietary |

Permissive licenses let others close their changes. Copyleft licenses make others share their changes on the same terms.
Copyleft only applies when someone distributes the code. Using it inside an organization doesn't trigger it, except for the network clause in the EUPL.

## Pros and cons

**MIT.** Short, and everyone knows it.
- Pro: the easiest for others to adopt. Fits almost any other license.
- Con: no explicit patent grant. Anyone can take it closed.

**Apache-2.0.** MIT's freedoms, in a longer and more careful text.
- Pro: an explicit patent grant, and it ends for anyone who sues over patents. Companies' lawyers like it.
- Con: changed files must say they were changed. Can't be combined with code under GPL 2.0 only.

**BSD-3-Clause.** Like MIT, plus a rule against using your name to promote theirs.
- Pro: as easy to adopt as MIT.
- Con: little practical difference from MIT, and no patent grant either.

**MPL-2.0.** Copyleft for your files, not for the whole program.
- Pro: changes to your files stay open, while your code can still sit inside closed products. A middle way.
- Con: the file-by-file rule takes a moment to explain.

**GPL-3.0-or-later.** Anything built on it and distributed must be GPL too.
- Pro: derived work stays open, always.
- Con: many companies won't use GPL dependencies at all. Not compatible with every other license.

**EUPL-1.2.** The European Commission's copyleft license.
- Pro: legally valid in all EU languages, and written for EU law. Common for Swedish public sector code. Compatible with GPL, MPL and several others, listed in the license itself.
- Con: less known outside Europe. Covers use over a network too, so a hosted service has to share its changes.

**Proprietary.** All rights reserved.
- Pro: you keep full control. The project gets the classifier `Private :: Do Not Upload`, so PyPI rejects an upload made by mistake.
- Con: a public repo is still readable, but nobody may legally reuse it.

## More

- [choosealicense.com](https://choosealicense.com): GitHub's guide, with a comparison of what each license allows.
- [EUPL](https://interoperable-europe.ec.europa.eu/collection/eupl): the EU's pages on the EUPL, and its compatible licenses.
- [Open Source Initiative](https://opensource.org/licenses): the approved open source licenses.
