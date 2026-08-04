![Version](https://img.shields.io/github/v/release/Chorale-Corpus/data?display_name=tag)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.17229783.svg)](https://doi.org/10.5281/zenodo.17229783)
![GitHub repo size](https://img.shields.io/github/repo-size/Chorale-Corpus/data)
![License](https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-9cf)


This is the README file for the meta-corpus of the [Chorale Corpus initiative](https://github.com/Chorale-Corpus), a multi-institutional effort to bring together a wide collection of digital chorale transcriptions for musicians and researchers.

When you use (parts of) this dataset in your work, please read and cite the accompanying data report:

_Gerhardt, K., Hentschel, J., Phan, V. D., Kirsch, M., Kirsch, K., & Gotham, M. R. H. (2026). Beyond Ba(t)ch: A Multimodal Meta-Corpus of Digital Chorale Transcriptions and Related Data. Transactions of the International Society for Music Information Retrieval, 9(1), 440–455. https://doi.org/10.5334/tismir.226_

# Beyond Ba(t)ch: A Multimodal Meta-Corpus of Digital Chorale Transcriptions and Related Data

Chorales (broadly speaking, hymns) have featured prominently in the musical life of Western cultures for hundreds of years — and, more recently, as a focus of attention in computational approaches to music, where the dominance of 'the Bach Chorales' is a strange quirk of history. This meta-corpus brings together a wider collection of chorales, still centred on Germany and the 18th century, but featuring more collections from that regional-temporal centre and expanding beyond it.

The meta-corpus combines the following sub-corpora, included as git submodules (DOI links always point at the latest version of the respective sub-corpus):

* Georg Christian Apel (1775–1841) – Vollständiges Choralbuch [[DOI](https://doi.org/10.5281/zenodo.21798363)][[repo](https://github.com/Chorale-Corpus/Apel_GC)][[ZIP](https://github.com/Chorale-Corpus/Apel_GC/archive/refs/heads/main.zip)]
* J.S. Bach – 389 Chorale Settings (Choralgesänge) [[DOI](https://doi.org/10.5281/zenodo.21798158)][[repo](https://github.com/Chorale-Corpus/Bach_JS)][[ZIP](https://github.com/Chorale-Corpus/Bach_JS/archive/refs/heads/main.zip)]
* Claude Goudimel – The Geneva Psalter [[DOI](https://doi.org/10.5281/zenodo.17234553)][[repo](https://github.com/Chorale-Corpus/Goudimel_C)][[ZIP](https://github.com/Chorale-Corpus/Goudimel_C/archive/refs/heads/main.zip)]
* Johann Christian Kittel – 'Vierstimmige Choräle' and '24 Choräle mit acht verschiedenen Bässen' [[DOI](https://doi.org/10.5281/zenodo.21797367)][[repo](https://github.com/Chorale-Corpus/Kittel_JC)][[ZIP](https://github.com/Chorale-Corpus/Kittel_JC/archive/refs/heads/main.zip)]
* Johann Balthasar Rein (1714–1794) – Vierstimmig Choralbuch [[DOI](https://doi.org/10.5281/zenodo.21798095)][[repo](https://github.com/Chorale-Corpus/Rein_JB)][[ZIP](https://github.com/Chorale-Corpus/Rein_JB/archive/refs/heads/main.zip)]
* Niels Schiørring (1743–1789) – Choralbook [[DOI](https://doi.org/10.5281/zenodo.21796999)][[repo](https://github.com/Chorale-Corpus/Schiorring)][[ZIP](https://github.com/Chorale-Corpus/Schiorring/archive/refs/heads/main.zip)]
* Bendix Friedrich Zinck (1715–1799) – Vollständige Sammlung der Melodien [[DOI](https://doi.org/10.5281/zenodo.21798059)][[repo](https://github.com/Chorale-Corpus/Zinck_BF)][[ZIP](https://github.com/Chorale-Corpus/Zinck_BF/archive/refs/heads/main.zip)]

## Getting the data

* download individual sub-corpora as ZIP files using the URLs provided above
* download a [Frictionless Datapackage](https://specs.frictionlessdata.io/data-package/) that includes concatenations of the TSV files of all sub-corpora and a JSON descriptor:
  * [data.zip](https://github.com/Chorale-Corpus/data/releases/latest/download/data.zip)
  * [data.datapackage.json](https://github.com/Chorale-Corpus/data/releases/latest/download/data.datapackage.json)
* clone the repo with all submodules:

      git clone --recursive -j8 git@github.com:Chorale-Corpus/data.git

  where `-j8` means running 8 jobs in parallel.

## Data Formats

Every sub-corpus follows the same layout; see the individual sub-corpus READMEs for details and provenance. Information related to one and the same chorale is represented in multiple formats, with identical filename prefixes acting as IDs:

* an uncompressed [MuseScore](https://musescore.org) 3.6.2 file (`.mscx`), the authoritative format;
* an [MEI](https://music-encoding.org/) file (`MEI/`) and a musicXML file (`musicXML/`), both automatically converted from the MuseScore file using MuseScore 4 — convenient, but without guarantee of perfect congruence with the source files;
* three TSV tables extracted with [ms3](https://ms3.readthedocs.io/): `notes/`, `measures/`, and `chords/` (the latter containing markup such as lyrics and bass figures), each accompanied by a JSON descriptor following the [Frictionless specification](https://specs.frictionlessdata.io/tabular-data-resource/).

In addition, each sub-corpus comes with a `metadata.tsv` (one row per chorale), and this meta-repo provides the concatenation of all of them as [`data.metadata.tsv`](./data.metadata.tsv), described by [`data.metadata.resource.json`](./data.metadata.resource.json). The scripts used for maintaining the meta-corpus (score conversion, metadata concatenation) are in the [`code/`](./code) folder.

### Opening Scores

You can open the scores in the sub-corpora with the free and open source score editor [MuseScore](https://musescore.org). Please note that the authoritative `.mscx` files are edited with [MuseScore 3.6.2](https://github.com/musescore/MuseScore/releases/tag/v3.6.2) exclusively, whereas the MEI and musicXML versions are generated from them using MuseScore 4.

### Opening TSV files in a spreadsheet

Tab-separated value (TSV) files are like Comma-separated value (CSV) files and can be opened with most modern text editors. However, for correctly displaying the columns, you might want to use a spreadsheet or an addon for your favourite text editor. When you use a spreadsheet such as Excel, it might annoy you by interpreting fractions as dates. This can be circumvented by using `Data --> From Text/CSV` or the free alternative [LibreOffice Calc](https://www.libreoffice.org/download/download/). Other than that, TSV data can be loaded with every modern programming language.

### Loading TSV files in Python

Since the TSV files contain null values, lists, fractions, and numbers that are to be treated as strings, you may want to use this code to load any TSV files related to this repository (provided you're doing it in Python). After a quick `pip install -U ms3` (requires Python 3.10 or later) you'll be able to load any TSV like this:

```python
import ms3

metadata = ms3.load_tsv("data.metadata.tsv")               # metadata for all chorales
notes = ms3.load_tsv("Apel_GC/notes/A-MCAU_AP1832-001_SID026.notes.tsv")
```

You can look up what any column means in the documentation of ms3: https://ms3.readthedocs.io/columns

## Version history

See the [GitHub releases](https://github.com/Chorale-Corpus/data/releases).

## Questions, Suggestions, Corrections, Bug Reports

Please [create an issue](https://github.com/Chorale-Corpus/data/issues) and/or feel free to fork and submit pull requests.

## Cite as

> Gerhardt, K., Hentschel, J., Phan, V. D., Kirsch, M., Kirsch, K., & Gotham, M. R. H. (2026). Beyond Ba(t)ch: A Multimodal Meta-Corpus of Digital Chorale Transcriptions and Related Data. Transactions of the International Society for Music Information Retrieval, 9(1), 440–455. https://doi.org/10.5334/tismir.226

## License

Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

![cc-by-nc-sa-image](https://licensebuttons.net/l/by-nc-sa/4.0/88x31.png)

## Maintenance: releasing a new version of this `Chorale-Corpus` meta-repo

The sub-corpora release independently: every merged pull request in a sub-corpus repository triggers its `version_release.yml` workflow, which bumps the version tag, updates `.zenodo.json`, `CITATION.cff` and the README, creates a GitHub release with the datapackage artefacts, and thereby (via the Zenodo webhook) archives a new version on Zenodo. Updating this meta-repository afterwards involves the following steps.

### 1. Update the submodules

In a full recursive clone (see [Getting the data](#getting-the-data)), first create a release branch: start from the current tip of `main` and pick a fresh, version-specific branch name — branching off a stale local `main`, or re-using a branch name that already exists on the remote (e.g. from a previous release), will make the `git push` in step 3 fail with "failed to push some refs". Then pull the latest state of every sub-corpus and commit the moved submodule pointers right away — the next step requires a clean repository:

    git checkout main && git pull
    git checkout -b release-v2.2    # use the upcoming version number
    git submodule update --remote
    git submodule status    # verify that each submodule points at the intended (usually the latest tagged) commit
    git add Apel_GC Bach_JS Goudimel_C Kittel_JC Rein_JB Schiorring Zinck_BF
    git commit -m "updates submodules"

### 2. Regenerate the metadata

This step requires a completely clean repository: `ms3` refuses to run if there are any uncommitted changes — not only the submodule pointers committed in step 1, but also anything else you may have lying around in the working tree. Check with `git status` and commit or stash leftovers first. Then, with [ms3](https://ms3.readthedocs.io/) installed (`pip install -r code/requirements.txt`), run from the top level:

    python code/update_metadata.py

This re-concatenates the sub-corpora's `metadata.tsv` files into `data.metadata.tsv`, updates the [Frictionless](https://specs.frictionlessdata.io/) descriptor `data.metadata.resource.json`, and refreshes the overview tables at the bottom of this README. Review the diff, then commit:

    git add data.metadata.tsv data.metadata.resource.json README.md
    git commit -m "updates metadata"

### 3. Open a pull request and merge it

Push the release branch and open a pull request against `main`:

    git push -u origin release-v2.2

Do not push to `main` directly: **every merged PR produces a tag and a GitHub release.** On merge, the `version_release.yml` workflow bumps the minor version (add the PR label `major_version` for a major bump), rewrites the version string and all dates in `.zenodo.json`, `CITATION.cff`, and the README (committing as `ms3-bot`), pushes the tag, and creates a GitHub release with the artifacts of `ms3 transform`. The PR title and body become the release title and body, so write them for the public — and keep in mind that PR/release bodies render every line break literally, so use unwrapped paragraphs (one paragraph per line, as in this README).

### 4. Generate Chorale-Corpus-vX.Y.zip

A complete ZIP file is required for the Zenodo release. Contrary to the corpus directories, this needs to happen manually for meta-repositories which compile submodules because they appear as empty folders in the automatically generated ZIP files. So to create the file manually, head to the top level of your local clone, make sure it is clean and fully up to date (`git submodule update --init --recursive`), and do:

    zip -r Chorale-Corpus-v2.2.zip ./ -x '*.git*' '*.idea*'

replacing `v2.2` with the version number that the release workflow created in step 3. The `'*.idea*'` exemplifies how more exclusions can be added to the command (here, it's ignoring all directories called `.idea` and their contents).

### 5. Create the new version on Zenodo

The Zenodo webhook remains **disabled** for this repository because no files can be added to an automatically created release after the fact — and the automatically archived ZIP would have empty submodule folders. New versions are therefore created by hand:

1. Open the record via the concept DOI [10.5281/zenodo.17229783](https://doi.org/10.5281/zenodo.17229783) (always resolves to the latest version), log in, and click **New version**.
2. Remove the inherited file(s) and upload:
   * `Chorale-Corpus-vX.Y.zip` — the complete ZIP of this repository including all submodule content, created in step 4
   * `Chorale-Corpus.zip` — the datapackage with the concatenated TSV files, i.e. the asset `data.zip` of the GitHub release created in step 3, renamed
   * `Chorale-Corpus.datapackage.json` — its descriptor, i.e. the release asset `data.datapackage.json`, renamed
3. Update the metadata by hand — manual versions do *not* read `.zenodo.json` (only the GitHub webhook does): set the new version number and publication date, and bump the version in the related identifier pointing at the GitHub tree (`https://github.com/Chorale-Corpus/data/tree/vX.Y`). Authors, license, keywords, and the remaining related identifiers usually stay unchanged.
4. **Publish.** The new version receives its own DOI automatically; the concept DOI keeps resolving to the latest version.

# Overview

## Apel_GC

|        file_name        |measures|labels|
|-------------------------|-------:|-----:|
|A-MCAU_AP1832-001_SID026 |      22|     0|
|A-MCAU_AP1832-002a_SID042|      21|     0|
|A-MCAU_AP1832-003_SID001 |      17|     0|
|A-MCAU_AP1832-004_SID002 |      22|     0|
|A-MCAU_AP1832-005_SID090 |      17|     0|
|A-MCAU_AP1832-006_SID003 |      24|     0|
|A-MCAU_AP1832-007_SID039 |      17|     0|
|A-MCAU_AP1832-008_SID004 |      22|     0|
|A-MCAU_AP1832-009_SID005 |      28|     0|
|A-MCAU_AP1832-010_SID097 |      28|     0|
|A-MCAU_AP1832-017_SID086 |      23|     0|
|A-MCAU_AP1832-018_SID057 |      38|     0|
|A-MCAU_AP1832-019_SID083 |      21|     0|
|A-MCAU_AP1832-020_SID038 |      40|     0|
|A-MCAU_AP1832-021_SID006 |      23|     0|
|A-MCAU_AP1832-022_SID007 |      22|     0|
|A-MCAU_AP1832-023a_SID008|      24|     0|
|A-MCAU_AP1832-024_SID056 |      17|     0|
|A-MCAU_AP1832-027_SID009 |      19|     0|
|A-MCAU_AP1832-028_SID010 |      20|     0|
|A-MCAU_AP1832-029_SID012 |      31|     0|
|A-MCAU_AP1832-030a_SID014|      33|     0|
|A-MCAU_AP1832-031_SID066 |      28|     0|
|A-MCAU_AP1832-033_SID011 |      24|     0|
|A-MCAU_AP1832-034_SID033 |      20|     0|
|A-MCAU_AP1832-035_SID087 |      29|     0|
|A-MCAU_AP1832-040_SID016 |      19|     0|
|A-MCAU_AP1832-042_SID023 |      26|     0|
|A-MCAU_AP1832-043_SID062 |      17|     0|
|A-MCAU_AP1832-046b_SID017|      27|     0|
|A-MCAU_AP1832-047_SID018 |      26|     0|
|A-MCAU_AP1832-048_SID020 |      34|     0|
|A-MCAU_AP1832-050_SID015 |      29|     0|
|A-MCAU_AP1832-051_SID022 |      17|     0|
|A-MCAU_AP1832-054_SID027 |      22|     0|
|A-MCAU_AP1832-055_SID024 |      19|     0|
|A-MCAU_AP1832-057_SID028 |      31|     0|
|A-MCAU_AP1832-058_SID029 |      27|     0|
|A-MCAU_AP1832-062_SID030 |      19|     0|
|A-MCAU_AP1832-065_SID050 |      23|     0|
|A-MCAU_AP1832-067_SID031 |      32|     0|
|A-MCAU_AP1832-068a_SID032|      17|     0|
|A-MCAU_AP1832-069_SID040 |      19|     0|
|A-MCAU_AP1832-074_SID085 |      22|     0|
|A-MCAU_AP1832-075_SID034 |     231|     0|
|A-MCAU_AP1832-077_SID088 |      19|     0|
|A-MCAU_AP1832-078_SID036 |      17|     0|
|A-MCAU_AP1832-079a_SID035|      17|     0|
|A-MCAU_AP1832-080a_SID037|      22|     0|
|A-MCAU_AP1832-083_SID013 |      15|     0|
|A-MCAU_AP1832-086_SID096 |      40|     0|
|A-MCAU_AP1832-087_SID046 |      25|     0|
|A-MCAU_AP1832-088_SID041 |      35|     0|
|A-MCAU_AP1832-089_SID021 |      27|     0|
|A-MCAU_AP1832-091_SID043 |      24|     0|
|A-MCAU_AP1832-092a_SID095|      25|     0|
|A-MCAU_AP1832-093_SID044 |      20|     0|
|A-MCAU_AP1832-095a_SID089|      17|     0|
|A-MCAU_AP1832-096_SID058 |      24|     0|
|A-MCAU_AP1832-097_SID045 |      43|     0|
|A-MCAU_AP1832-100_SID064 |      40|     0|
|A-MCAU_AP1832-102_SID047 |      18|     0|
|A-MCAU_AP1832-105_SID025 |      22|     0|
|A-MCAU_AP1832-109_SID048 |      15|     0|
|A-MCAU_AP1832-110_SID076 |      13|     0|
|A-MCAU_AP1832-111_SID068 |      20|     0|
|A-MCAU_AP1832-112_SID093 |      18|     0|
|A-MCAU_AP1832-114_SID059 |      22|     0|
|A-MCAU_AP1832-115a_SID049|      37|     0|
|A-MCAU_AP1832-118_SID065 |      29|     0|
|A-MCAU_AP1832-121_SID052 |      26|     0|
|A-MCAU_AP1832-122_SID053 |      21|     0|
|A-MCAU_AP1832-123_SID092 |      17|     0|
|A-MCAU_AP1832-124a_SID060|      21|     0|
|A-MCAU_AP1832-128a_SID094|      17|     0|
|A-MCAU_AP1832-130_SID061 |      29|     0|
|A-MCAU_AP1832-133_SID063 |      21|     0|
|A-MCAU_AP1832-140a_SID067|      41|     0|
|A-MCAU_AP1832-145_SID069 |      25|     0|
|A-MCAU_AP1832-146_SID070 |      23|     0|
|A-MCAU_AP1832-147_SID071 |      17|     0|
|A-MCAU_AP1832-149_SID072 |      23|     0|
|A-MCAU_AP1832-151_SID073 |      32|     0|
|A-MCAU_AP1832-152_SID074 |      20|     0|
|A-MCAU_AP1832-154_SID075 |      22|     0|
|A-MCAU_AP1832-155_SID077 |      26|     0|
|A-MCAU_AP1832-157_SID055 |      16|     0|
|A-MCAU_AP1832-160_SID091 |      24|     0|
|A-MCAU_AP1832-161_SID078 |      29|     0|
|A-MCAU_AP1832-163_SID079 |      17|     0|
|A-MCAU_AP1832-167a_SID080|      19|     0|
|A-MCAU_AP1832-168_SID081 |      30|     0|
|A-MCAU_AP1832-169_SID019 |      34|     0|
|A-MCAU_AP1832-171a_SID082|      39|     0|
|A-MCAU_AP1832-172_SID051 |      56|     0|
|A-MCAU_AP1832-173_SID084 |      47|     0|


## Bach_JS

|file_name|measures|labels|
|---------|-------:|-----:|
|B001     |      10|     0|
|B002     |      11|     0|
|B003     |       8|     0|
|B004     |      10|     0|
|B005     |      10|     0|
|B006     |      17|     0|
|B007     |      11|     0|
|B008     |       8|     0|
|B009     |      16|     0|
|B010     |      12|     0|
|B011     |      10|     0|
|B012     |      10|     0|
|B013     |      10|     0|
|B014     |      10|     0|
|B015     |      20|     0|
|B016     |      16|     0|
|B017     |      12|     0|
|B018     |      12|     0|
|B019     |      12|     0|
|B020     |      10|     0|
|B021     |       8|     0|
|B022     |      22|     0|
|B023     |      17|     0|
|B024     |      11|     0|
|B025     |      12|     0|
|B026     |      12|     0|
|B027     |      12|     0|
|B028     |      12|     0|
|B029     |      12|     0|
|B030     |      21|     0|
|B031     |      13|     0|
|B032     |      12|     0|
|B033     |      10|     0|
|B034     |       8|     0|
|B035     |      15|     0|
|B036     |      29|     0|
|B037     |       9|     0|
|B038     |      12|     0|
|B039     |      12|     0|
|B040     |      12|     0|
|B041     |      12|     0|
|B042     |      16|     0|
|B043     |      14|     0|
|B044     |      14|     0|
|B045     |      18|     0|
|B046     |       8|     0|
|B047     |      19|     0|
|B048     |      17|     0|
|B049     |      17|     0|
|B050     |      17|     0|
|B051     |      15|     0|
|B052     |      12|     0|
|B053     |       6|     0|
|B054     |      12|     0|
|B055     |      12|     0|
|B056     |      12|     0|
|B057     |      16|     0|
|B058     |       8|     0|
|B059     |      11|     0|
|B060     |      14|     0|
|B061     |       8|     0|
|B062     |      16|     0|
|B063     |      16|     0|
|B064     |      14|     0|
|B065     |       9|     0|
|B066     |       9|     0|
|B067     |      16|     0|
|B068     |       9|     0|
|B069     |       9|     0|
|B070     |      16|     0|
|B071     |      14|     0|
|B072     |      13|     0|
|B073     |      13|     0|
|B074     |      12|     0|
|B075     |      11|     0|
|B076     |      12|     0|
|B077     |      24|     0|
|B078     |      13|     0|
|B079     |       8|     0|
|B080     |      12|     0|
|B081     |      22|     0|
|B082     |      22|     0|
|B083     |      18|     0|
|B084     |      18|     0|
|B085     |      16|     0|
|B086     |      10|     0|
|B087     |      10|     0|
|B088     |      10|     0|
|B089     |      10|     0|
|B090     |      10|     0|
|B091     |      20|     0|
|B092     |      10|     0|
|B093     |      13|     0|
|B094     |      10|     0|
|B095     |      17|     0|
|B096     |      16|     0|
|B097     |      17|     0|
|B098     |      26|     0|
|B099     |      27|     0|
|B100     |      13|     0|
|B101     |      13|     0|
|B102     |      13|     0|
|B103     |      14|     0|
|B104     |      13|     0|
|B105     |      20|     0|
|B106     |       9|     0|
|B107     |      10|     0|
|B108     |      10|     0|
|B109     |      10|     0|
|B110     |      10|     0|
|B111     |      12|     0|
|B112     |      10|     0|
|B113     |      16|     0|
|B114     |       8|     0|
|B115     |      13|     0|
|B116     |      11|     0|
|B117     |      38|     0|
|B118     |      16|     0|
|B119     |      20|     0|
|B120     |      11|     0|
|B121     |      11|     0|
|B122     |      22|     0|
|B123     |      17|     0|
|B124     |      12|     0|
|B125     |      12|     0|
|B126     |      12|     0|
|B127     |      10|     0|
|B128     |      10|     0|
|B129     |      16|     0|
|B130     |      10|     0|
|B131     |      16|     0|
|B132     |      16|     0|
|B133     |      48|     0|
|B134     |      20|     0|
|B135     |      16|     0|
|B136     |      14|     0|
|B137     |       9|     0|
|B138     |      10|     0|
|B139     |       8|     0|
|B140     |      10|     0|
|B141     |      11|     0|
|B142     |      11|     0|
|B143     |      11|     0|
|B144     |      11|     0|
|B145     |       8|     0|
|B146     |       8|     0|
|B147     |      12|     0|
|B148     |      12|     0|
|B149     |      10|     0|
|B150     |      12|     0|
|B151     |      13|     0|
|B152     |      19|     0|
|B153     |      19|     0|
|B154     |      21|     0|
|B155     |      20|     0|
|B156     |      12|     0|
|B157     |      12|     0|
|B158     |      12|     0|
|B159     |      12|     0|
|B160     |      12|     0|
|B161     |      12|     0|
|B162     |      12|     0|
|B163     |      12|     0|
|B164     |      12|     0|
|B165     |      12|     0|
|B166     |      11|     0|
|B167     |      11|     0|
|B168     |      11|     0|
|B169     |      11|     0|
|B170     |       9|     0|
|B171     |      24|     0|
|B172     |      21|     0|
|B173     |      24|     0|
|B174     |      10|     0|
|B175     |      15|     0|
|B176     |      13|     0|
|B177     |      12|     0|
|B178     |      17|     0|
|B179     |      16|     0|
|B180     |      18|     0|
|B181     |      12|     0|
|B182     |       9|     0|
|B183     |      13|     0|
|B184     |      13|     0|
|B185     |      12|     0|
|B186     |      14|     0|
|B187     |      12|     0|
|B188     |      16|     0|
|B189     |      16|     0|
|B190     |      20|     0|
|B191     |      16|     0|
|B192     |      16|     0|
|B193     |      16|     0|
|B194     |      16|     0|
|B195     |      13|     0|
|B196     |      19|     0|
|B197     |      13|     0|
|B198     |      13|     0|
|B199     |      13|     0|
|B200     |      13|     0|
|B201     |      13|     0|
|B202     |      13|     0|
|B203     |      30|     0|
|B204     |      32|     0|
|B205     |      20|     0|
|B206     |      12|     0|
|B207     |      11|     0|
|B208     |       9|     0|
|B209     |       8|     0|
|B210     |      16|     0|
|B211     |      12|     0|
|B212     |      14|     0|
|B213     |      11|     0|
|B214     |      12|     0|
|B215     |      32|     0|
|B216     |      14|     0|
|B217     |      12|     0|
|B218     |       8|     0|
|B219     |      22|     0|
|B220     |      28|     0|
|B221     |      24|     0|
|B222     |      28|     0|
|B223     |      13|     0|
|B224     |      13|     0|
|B225     |      40|     0|
|B226     |      16|     0|
|B227     |      15|     0|
|B228     |      10|     0|
|B229     |      16|     0|
|B230     |      13|     0|
|B231     |      13|     0|
|B232     |      19|     0|
|B233     |      10|     0|
|B234     |      10|     0|
|B235     |      10|     0|
|B236     |      10|     0|
|B237     |       8|     0|
|B238     |       8|     0|
|B239     |       8|     0|
|B240     |      16|     0|
|B241     |       9|     0|
|B242     |      13|     0|
|B243     |      13|     0|
|B244     |      13|     0|
|B245     |      13|     0|
|B246     |      13|     0|
|B247     |      13|     0|
|B248     |      15|     0|
|B249     |      12|     0|
|B250     |      12|     0|
|B251     |      12|     0|
|B252     |      27|     0|
|B253     |       8|     0|
|B254     |      14|     0|
|B255     |      14|     0|
|B256     |      15|     0|
|B257     |      12|     0|
|B258     |      12|     0|
|B259     |      48|     0|
|B260     |       8|     0|
|B261     |      10|     0|
|B262     |      10|     0|
|B263     |      10|     0|
|B264     |       8|     0|
|B265     |       8|     0|
|B266     |       8|     0|
|B267     |      16|     0|
|B268     |      16|     0|
|B269     |      19|     0|
|B270     |      36|     0|
|B271     |      37|     0|
|B272     |      36|     0|
|B273     |      18|     0|
|B274     |       8|     0|
|B275     |      13|     0|
|B276     |      10|     0|
|B277     |      16|     0|
|B278     |      16|     0|
|B279     |      16|     0|
|B280     |      16|     0|
|B281     |      16|     0|
|B282     |      12|     0|
|B283     |      14|     0|
|B284     |      18|     0|
|B285     |      11|     0|
|B286     |      18|     0|
|B287     |      21|     0|
|B288     |       8|     0|
|B289     |      12|     0|
|B290     |      12|     0|
|B291     |      12|     0|
|B292     |      12|     0|
|B293     |      12|     0|
|B294     |      12|     0|
|B295     |      12|     0|
|B296     |      12|     0|
|B297     |      12|     0|
|B298     |      12|     0|
|B299     |      11|     0|
|B300     |      11|     0|
|B301     |      27|     0|
|B302     |      16|     0|
|B303     |      12|     0|
|B304     |      15|     0|
|B305     |      16|     0|
|B306     |      11|     0|
|B307     |      14|     0|
|B308     |      28|     0|
|B309     |      13|     0|
|B310     |      15|     0|
|B311     |      32|     0|
|B312     |      10|     0|
|B313     |      10|     0|
|B314     |      12|     0|
|B315     |      12|     0|
|B316     |      12|     0|
|B317     |      12|     0|
|B318     |      12|     0|
|B319     |      12|     0|
|B320     |      12|     0|
|B321     |      27|     0|
|B322     |      27|     0|
|B323     |       8|     0|
|B324     |      12|     0|
|B325     |      16|     0|
|B326     |      12|     0|
|B327     |      16|     0|
|B328     |      12|     0|
|B329     |      36|     0|
|B330     |      14|     0|
|B331     |      10|     0|
|B332     |      10|     0|
|B333     |      10|     0|
|B334     |      13|     0|
|B335     |      12|     0|
|B336     |      16|     0|
|B337     |      10|     0|
|B338     |      10|     0|
|B339     |      10|     0|
|B340     |      10|     0|
|B341     |      10|     0|
|B342     |      12|     0|
|B343     |      15|     0|
|B344     |      14|     0|
|B345     |      15|     0|
|B346     |      14|     0|
|B347     |      14|     0|
|B348     |      12|     0|
|B349     |      25|     0|
|B350     |      22|     0|
|B351     |      16|     0|
|B352     |      14|     0|
|B353     |      15|     0|
|B354     |      15|     0|
|B355     |      15|     0|
|B356     |      15|     0|
|B357     |      11|     0|
|B358     |       9|     0|
|B359     |       8|     0|
|B360     |      12|     0|
|B361     |      12|     0|
|B362     |      12|     0|
|B363     |      12|     0|
|B364     |      12|     0|
|B365     |      12|     0|
|B366     |      21|     0|
|B367     |       9|     0|
|B368     |       9|     0|
|B369     |      10|     0|
|B370     |       9|     0|
|B371     |       9|     0|
|B372     |       9|     0|
|B373     |       9|     0|
|B374     |      11|     0|
|B375     |      14|     0|
|B376     |      14|     0|
|B377     |      14|     0|
|B378     |      14|     0|
|B379     |      11|     0|
|B380     |      10|     0|
|B381     |      11|     0|
|B382     |      32|     0|
|B383     |      10|     0|
|B384     |      10|     0|
|B385     |      10|     0|
|B386     |      10|     0|
|B387     |      25|     0|
|B388     |      10|     0|
|B389     |       8|     0|


## Goudimel_C

|     file_name     |measures|labels|
|-------------------|-------:|-----:|
|Goudimel_001_modern|      28|     0|
|Goudimel_003_modern|      33|     0|
|Goudimel_021_modern|      19|     0|
|Goudimel_025_modern|      27|     0|
|Goudimel_029_modern|      27|     0|
|Goudimel_032_modern|      35|     0|
|Goudimel_035_modern|      28|     0|
|Goudimel_036_modern|      36|     0|
|Goudimel_042_modern|      27|     0|
|Goudimel_043_modern|      20|     0|
|Goudimel_047_modern|      24|     0|
|Goudimel_049_modern|      34|     0|
|Goudimel_052_modern|      18|     0|
|Goudimel_054_modern|      28|     0|
|Goudimel_056_modern|      31|     0|
|Goudimel_060_modern|      29|     0|
|Goudimel_066_modern|      55|     0|
|Goudimel_068_modern|      36|     0|
|Goudimel_073_modern|      29|     0|
|Goudimel_075_modern|      18|     0|
|Goudimel_079_modern|      35|     0|
|Goudimel_081_modern|      14|     0|
|Goudimel_084_modern|      29|     0|
|Goudimel_089_modern|      31|     0|
|Goudimel_097_modern|      24|     0|
|Goudimel_098_modern|      28|     0|
|Goudimel_099_modern|      17|     0|
|Goudimel_101_modern|      15|     0|
|Goudimel_105_modern|      22|     0|
|Goudimel_108_modern|      29|     0|
|Goudimel_118_modern|      28|     0|
|Goudimel_119_modern|      26|     0|
|Goudimel_122_modern|      35|     0|
|Goudimel_123_modern|      27|     0|
|Goudimel_124_modern|      22|     0|
|Goudimel_127_modern|      20|     0|
|Goudimel_133_modern|      25|     0|
|Goudimel_135_modern|      19|     0|
|Goudimel_138_modern|      32|     0|
|Goudimel_140_modern|      15|     0|
|Goudimel_150_modern|      24|     0|


## Kittel_JC

|        file_name        |measures|labels|
|-------------------------|-------:|-----:|
|001_Chorale_1_Bass_1     |      17|     0|
|002_Chorale_1_Bass_2     |      17|     0|
|003_Chorale_1_Bass_3     |      17|     0|
|004_Chorale_1_Bass_4     |      17|     0|
|005_Chorale_1_Bass_5     |      17|     0|
|006_Chorale_1_Bass_6     |      17|     0|
|007_Chorale_1_Bass_7     |      17|     0|
|008_Chorale_1_Bass_8     |      17|     0|
|009_Chorale_2_Bass_1     |      27|     0|
|010_Chorale_2_Bass_2     |      27|     0|
|011_Chorale_2_Bass_3     |      27|     0|
|012_Chorale_2_Bass_4     |      27|     0|
|013_Chorale_2_Bass_5     |      27|     0|
|014_Chorale_2_Bass_6     |      27|     0|
|015_Chorale_2_Bass_7     |      27|     0|
|016_Chorale_2_Bass_8     |      27|     0|
|017_Chorale_3_Bass_1     |      25|     0|
|018_Chorale_3_Bass_2     |      25|     0|
|019_Chorale_3_Bass_3     |      25|     0|
|020_Chorale_3_Bass_4     |      26|     0|
|021_Chorale_3_Bass_5     |      25|     0|
|022_Chorale_3_Bass_6     |      25|     0|
|023_Chorale_3_Bass_7     |      25|     0|
|024_Chorale_3_Bass_8     |      27|     0|
|025_Chorale_4_Bass_1     |      20|     0|
|026_Chorale_4_Bass_2     |      20|     0|
|027_Chorale_4_Bass_3     |      20|     0|
|028_Chorale_4_Bass_4     |      20|     0|
|029_Chorale_4_Bass_5     |      20|     0|
|030_Chorale_4_Bass_6     |      20|     0|
|031_Chorale_4_Bass_7     |      20|     0|
|032_Chorale_4_Bass_8     |      20|     0|
|033_Chorale_5_Bass_1     |      20|     0|
|034_Chorale_5_Bass_2     |      20|     0|
|035_Chorale_5_Bass_3     |      20|     0|
|036_Chorale_5_Bass_4     |      20|     0|
|037_Chorale_5_Bass_5     |      20|     0|
|038_Chorale_5_Bass_6     |      20|     0|
|039_Chorale_5_Bass_7     |      20|     0|
|040_Chorale_5_Bass_8     |      20|     0|
|041_Chorale_6_Bass_1     |      17|     0|
|042_Chorale_6_Bass_2     |      17|     0|
|043_Chorale_6_Bass_3     |      17|     0|
|044_Chorale_6_Bass_4     |      17|     0|
|045_Chorale_6_Bass_5     |      17|     0|
|046_Chorale_6_Bass_6     |      17|     0|
|047_Chorale_6_Bass_7     |      17|     0|
|048_Chorale_6_Bass_8     |      18|     0|
|049_Chorale_7_Bass_1     |      19|     0|
|050_Chorale_7_Bass_2     |      19|     0|
|051_Chorale_7_Bass_3     |      19|     0|
|052_Chorale_7_Bass_4     |      19|     0|
|053_Chorale_7_Bass_5     |      19|     0|
|054_Chorale_7_Bass_6     |      19|     0|
|055_Chorale_7_Bass_7     |      19|     0|
|056_Chorale_7_Bass_8     |      19|     0|
|057_Chorale_8_Bass_1     |      25|     0|
|058_Chorale_8_Bass_2     |      25|     0|
|059_Chorale_8_Bass_3     |      25|     0|
|060_Chorale_8_Bass_4     |      25|     0|
|061_Chorale_8_Bass_5     |      25|     0|
|062_Chorale_8_Bass_6     |      25|     0|
|063_Chorale_8_Bass_7     |      25|     0|
|064_Chorale_8_Bass_8     |      25|     0|
|065_Chorale_9_Bass_1     |      20|     0|
|066_Chorale_9_Bass_2     |      20|     0|
|067_Chorale_9_Bass_3     |      20|     0|
|068_Chorale_9_Bass_4     |      20|     0|
|069_Chorale_9_Bass_5     |      20|     0|
|070_Chorale_9_Bass_6     |      20|     0|
|071_Chorale_9_Bass_7     |      21|     0|
|072_Chorale_9_Bass_8     |      20|     0|
|073_Chorale_10_Bass_1    |      18|     0|
|074_Chorale_10_Bass_2    |      18|     0|
|075_Chorale_10_Bass_3    |      18|     0|
|076_Chorale_10_Bass_4    |      18|     0|
|077_Chorale_10_Bass_5    |      18|     0|
|078_Chorale_10_Bass_6    |      18|     0|
|079_Chorale_10_Bass_7    |      18|     0|
|080_Chorale_10_Bass_8    |      18|     0|
|081_Chorale_11_Bass_1    |      27|     0|
|082_Chorale_11_Bass_2    |      27|     0|
|083_Chorale_11_Bass_3    |      27|     0|
|084_Chorale_11_Bass_4    |      27|     0|
|085_Chorale_11_Bass_5    |      27|     0|
|086_Chorale_11_Bass_6    |      27|     0|
|087_Chorale_11_Bass_7    |      27|     0|
|088_Chorale_11_Bass_8    |      27|     0|
|089_Chorale_12_Bass_1    |      18|     0|
|090_Chorale_12_Bass_2    |      18|     0|
|091_Chorale_12_Bass_3    |      18|     0|
|092_Chorale_12_Bass_4    |      18|     0|
|093_Chorale_12_Bass_5    |      18|     0|
|094_Chorale_12_Bass_6    |      18|     0|
|095_Chorale_12_Bass_7    |      18|     0|
|096_Chorale_12_Bass_8    |      18|     0|
|097_Chorale_13_Bass_1    |      23|     0|
|098_Chorale_13_Bass_2    |      23|     0|
|099_Chorale_13_Bass_3    |      23|     0|
|100_Chorale_13_Bass_4    |      23|     0|
|101_Chorale_13_Bass_5    |      23|     0|
|102_Chorale_13_Bass_6    |      23|     0|
|103_Chorale_13_Bass_7    |      23|     0|
|104_Chorale_13_Bass_8    |      23|     0|
|105_Chorale_14_Bass_1    |      27|     0|
|106_Chorale_14_Bass_2    |      27|     0|
|107_Chorale_14_Bass_3    |      27|     0|
|108_Chorale_14_Bass_4    |      27|     0|
|109_Chorale_14_Bass_5    |      27|     0|
|110_Chorale_14_Bass_6    |      28|     0|
|111_Chorale_14_Bass_7    |      27|     0|
|112_Chorale_14_Bass_8    |      27|     0|
|113_Chorale_15_Bass_1    |      26|     0|
|114_Chorale_15_Bass_2    |      26|     0|
|115_Chorale_15_Bass_3    |      26|     0|
|116_Chorale_15_Bass_4    |      26|     0|
|117_Chorale_15_Bass_5    |      26|     0|
|118_Chorale_15_Bass_6    |      26|     0|
|119_Chorale_15_Bass_7    |      26|     0|
|120_Chorale_15_Bass_8    |      26|     0|
|121_Chorale_16_Bass_1    |      17|     0|
|122_Chorale_16_Bass_2    |      17|     0|
|123_Chorale_16_Bass_3    |      17|     0|
|124_Chorale_16_Bass_4    |      17|     0|
|125_Chorale_16_Bass_5    |      17|     0|
|126_Chorale_16_Bass_6    |      17|     0|
|127_Chorale_16_Bass_7    |      17|     0|
|128_Chorale_16_Bass_8    |      18|     0|
|129_Chorale_17_Bass_1    |      20|     0|
|130_Chorale_17_Bass_2    |      20|     0|
|131_Chorale_17_Bass_3    |      20|     0|
|132_Chorale_17_Bass_4    |      20|     0|
|133_Chorale_17_Bass_5    |      20|     0|
|134_Chorale_17_Bass_6    |      20|     0|
|135_Chorale_17_Bass_7    |      20|     0|
|136_Chorale_17_Bass_8    |      20|     0|
|137_Chorale_18_Bass_1    |      31|     0|
|138_Chorale_18_Bass_2    |      31|     0|
|139_Chorale_18_Bass_3    |      31|     0|
|140_Chorale_18_Bass_4    |      31|     0|
|141_Chorale_18_Bass_5    |      31|     0|
|142_Chorale_18_Bass_6    |      31|     0|
|143_Chorale_18_Bass_7    |      31|     0|
|144_Chorale_18_Bass_8    |      31|     0|
|145_Chorale_19_Bass_1    |      24|     0|
|146_Chorale_19_Bass_2    |      24|     0|
|147_Chorale_19_Bass_3    |      24|     0|
|148_Chorale_19_Bass_4    |      24|     0|
|149_Chorale_19_Bass_5    |      24|     0|
|150_Chorale_19_Bass_6    |      24|     0|
|151_Chorale_19_Bass_7    |      24|     0|
|152_Chorale_19_Bass_8    |      27|     0|
|153_Chorale_20_Bass_1    |      33|     0|
|154_Chorale_20_Bass_2    |      33|     0|
|155_Chorale_20_Bass_3    |      33|     0|
|156_Chorale_20_Bass_4    |      33|     0|
|157_Chorale_20_Bass_5    |      33|     0|
|158_Chorale_20_Bass_6    |      33|     0|
|159_Chorale_20_Bass_7    |      33|     0|
|160_Chorale_20_Bass_8    |      33|     0|
|161_Chorale_21_Bass_1    |      25|     0|
|162_Chorale_21_Bass_2    |      25|     0|
|163_Chorale_21_Bass_3    |      26|     0|
|164_Chorale_21_Bass_4    |      25|     0|
|165_Chorale_21_Bass_5    |      25|     0|
|166_Chorale_21_Bass_6    |      25|     0|
|167_Chorale_21_Bass_7    |      27|     0|
|168_Chorale_21_Bass_8    |      27|     0|
|169_Chorale_22_Bass_1    |      31|     0|
|170_Chorale_22_Bass_2    |      31|     0|
|171_Chorale_22_Bass_3    |      31|     0|
|172_Chorale_22_Bass_4    |      31|     0|
|173_Chorale_22_Bass_5    |      31|     0|
|174_Chorale_22_Bass_6    |      31|     0|
|175_Chorale_22_Bass_7    |      31|     0|
|176_Chorale_22_Bass_8    |      31|     0|
|177_Chorale_23_Bass_1    |      28|     0|
|178_Chorale_23_Bass_2    |      28|     0|
|179_Chorale_23_Bass_3    |      28|     0|
|180_Chorale_23_Bass_4    |      28|     0|
|181_Chorale_23_Bass_5    |      28|     0|
|182_Chorale_23_Bass_6    |      28|     0|
|183_Chorale_23_Bass_7    |      28|     0|
|184_Chorale_23_Bass_8    |      28|     0|
|185_Chorale_23_Bass_9    |      28|     0|
|A-MCAU_KI1803-001_SID026 |      12|     0|
|A-MCAU_KI1803-002_SID042 |      10|     0|
|A-MCAU_KI1803-003_SID001 |       9|     0|
|A-MCAU_KI1803-004_SID002 |      12|     0|
|A-MCAU_KI1803-005_SID003 |      12|     0|
|A-MCAU_KI1803-006_SID039 |       9|     0|
|A-MCAU_KI1803-007_SID004 |      12|     0|
|A-MCAU_KI1803-008_SID005 |      16|     0|
|A-MCAU_KI1803-009_SID097 |      14|     0|
|A-MCAU_KI1803-010        |       8|     0|
|A-MCAU_KI1803-011        |      49|     0|
|A-MCAU_KI1803-012        |      14|     0|
|A-MCAU_KI1803-013        |      10|     0|
|A-MCAU_KI1803-014        |      11|     0|
|A-MCAU_KI1803-015        |       9|     0|
|A-MCAU_KI1803-016_SID086 |      12|     0|
|A-MCAU_KI1803-017_SID057 |      20|     0|
|A-MCAU_KI1803-018_SID083 |      11|     0|
|A-MCAU_KI1803-019_SID038 |      21|     0|
|A-MCAU_KI1803-020_SID006 |      12|     0|
|A-MCAU_KI1803-021_SID007 |      12|     0|
|A-MCAU_KI1803-022_SID008 |      13|     0|
|A-MCAU_KI1803-023_SID056 |       9|     0|
|A-MCAU_KI1803-024        |       9|     0|
|A-MCAU_KI1803-025        |       7|     0|
|A-MCAU_KI1803-026_SID090 |       9|     0|
|A-MCAU_KI1803-027_SID009 |       9|     0|
|A-MCAU_KI1803-028_SID010 |      10|     0|
|A-MCAU_KI1803-029_SID012 |      16|     0|
|A-MCAU_KI1803-030_SID013 |       8|     0|
|A-MCAU_KI1803-031a_SID014|      16|     0|
|A-MCAU_KI1803-031b       |      17|     0|
|A-MCAU_KI1803-032_SID066 |      14|     0|
|A-MCAU_KI1803-033        |       9|     0|
|A-MCAU_KI1803-034_SID011 |      12|     0|
|A-MCAU_KI1803-035_SID033 |      10|     0|
|A-MCAU_KI1803-036_SID087 |      15|     0|
|A-MCAU_KI1803-037        |      10|     0|
|A-MCAU_KI1803-038        |      16|     0|
|A-MCAU_KI1803-039        |       9|     0|
|A-MCAU_KI1803-040_SID016 |      10|     0|
|A-MCAU_KI1803-041        |      10|     0|
|A-MCAU_KI1803-042        |      16|     0|
|A-MCAU_KI1803-043        |      10|     0|
|A-MCAU_KI1803-044_SID017 |      14|     0|
|A-MCAU_KI1803-045_SID018 |      14|     0|
|A-MCAU_KI1803-046_SID020 |      18|     0|
|A-MCAU_KI1803-047_SID019 |      18|     0|
|A-MCAU_KI1803-048_SID015 |      15|     0|
|A-MCAU_KI1803-049_SID021 |      14|     0|
|A-MCAU_KI1803-050_SID022 |       9|     0|
|A-MCAU_KI1803-051        |      17|     0|
|A-MCAU_KI1803-052_SID023 |      15|     0|
|A-MCAU_KI1803-053_SID024 |      10|     0|
|A-MCAU_KI1803-054        |      16|     0|
|A-MCAU_KI1803-055        |      15|     0|
|A-MCAU_KI1803-056_SID027 |      12|     0|
|A-MCAU_KI1803-057_SID028 |      16|     0|
|A-MCAU_KI1803-058_SID029 |      14|     0|
|A-MCAU_KI1803-059        |      13|     0|
|A-MCAU_KI1803-060        |       9|     0|
|A-MCAU_KI1803-061_SID030 |      10|     0|
|A-MCAU_KI1803-062        |      16|     0|
|A-MCAU_KI1803-063        |      21|     0|
|A-MCAU_KI1803-064_SID031 |      24|     0|
|A-MCAU_KI1803-065_SID032 |       9|     0|
|A-MCAU_KI1803-066        |       8|     0|
|A-MCAU_KI1803-067        |      20|     0|
|A-MCAU_KI1803-068        |      15|     0|
|A-MCAU_KI1803-069        |      12|     0|
|A-MCAU_KI1803-070_SID034 |     205|     0|
|A-MCAU_KI1803-071        |      67|     0|
|A-MCAU_KI1803-072_SID088 |      10|     0|
|A-MCAU_KI1803-073_SID035 |       9|     0|
|A-MCAU_KI1803-074_SID037 |      12|     0|
|A-MCAU_KI1803-075_SID036 |       9|     0|
|A-MCAU_KI1803-076        |      17|     0|
|A-MCAU_KI1803-077        |      10|     0|
|A-MCAU_KI1803-078        |      10|     0|
|A-MCAU_KI1803-079        |      10|     0|
|A-MCAU_KI1803-080_SID096 |      21|     0|
|A-MCAU_KI1803-081_SID040 |      10|     0|
|A-MCAU_KI1803-082_SID041 |      15|     0|
|A-MCAU_KI1803-083        |      16|     0|
|A-MCAU_KI1803-084_SID043 |      13|     0|
|A-MCAU_KI1803-085_SID095 |      13|     0|
|A-MCAU_KI1803-086_SID044 |       9|     0|
|A-MCAU_KI1803-087        |      12|     0|
|A-MCAU_KI1803-088_SID089 |       9|     0|
|A-MCAU_KI1803-089_SID058 |      12|     0|
|A-MCAU_KI1803-090_SID046 |      13|     0|
|A-MCAU_KI1803-091_SID045 |      22|     0|
|A-MCAU_KI1803-092_SID047 |      10|     0|
|A-MCAU_KI1803-093a       |     543|     0|
|A-MCAU_KI1803-093b       |     139|     0|
|A-MCAU_KI1803-094        |      13|     0|
|A-MCAU_KI1803-095        |      17|     0|
|A-MCAU_KI1803-096_SID048 |       8|     0|
|A-MCAU_KI1803-097_SID076 |       7|     0|
|A-MCAU_KI1803-098_SID068 |      10|     0|
|A-MCAU_KI1803-099_SID093 |      10|     0|
|A-MCAU_KI1803-100_SID049 |      19|     0|
|A-MCAU_KI1803-101        |      18|     0|
|A-MCAU_KI1803-102_SID050 |      12|     0|
|A-MCAU_KI1803-103_SID051 |      24|     0|
|A-MCAU_KI1803-104a       |       9|     0|
|A-MCAU_KI1803-104b       |       9|     0|
|A-MCAU_KI1803-105_SID052 |      13|     0|
|A-MCAU_KI1803-106_SID053 |      11|     0|
|A-MCAU_KI1803-107_SID054 |      12|     0|
|A-MCAU_KI1803-108a_SID092|       8|     0|
|A-MCAU_KI1803-108b_SID092|       9|     0|
|A-MCAU_KI1803-109        |       8|     0|
|A-MCAU_KI1803-110_SID059 |      12|     0|
|A-MCAU_KI1803-111_SID060 |      11|     0|
|A-MCAU_KI1803-112        |      14|     0|
|A-MCAU_KI1803-113        |      15|     0|
|A-MCAU_KI1803-114        |      11|     0|
|A-MCAU_KI1803-115_SID094 |       9|     0|
|A-MCAU_KI1803-116_SID061 |      12|     0|
|A-MCAU_KI1803-117        |      11|     0|
|A-MCAU_KI1803-118_SID062 |       9|     0|
|A-MCAU_KI1803-119_SID063 |      11|     0|
|A-MCAU_KI1803-120a       |      22|     0|
|A-MCAU_KI1803-120b_SID064|      22|     0|
|A-MCAU_KI1803-120c       |      22|     0|
|A-MCAU_KI1803-121_SID067 |      17|     0|
|A-MCAU_KI1803-122        |      17|     0|
|A-MCAU_KI1803-123        |      13|     0|
|A-MCAU_KI1803-124_SID065 |      18|     0|
|A-MCAU_KI1803-125_SID025 |      12|     0|
|A-MCAU_KI1803-126        |      16|     0|
|A-MCAU_KI1803-127_SID069 |      13|     0|
|A-MCAU_KI1803-128_SID070 |      11|     0|
|A-MCAU_KI1803-129_SID071 |       9|     0|
|A-MCAU_KI1803-130_SID072 |      12|     0|
|A-MCAU_KI1803-131_SID073 |      17|     0|
|A-MCAU_KI1803-132_SID074 |      10|     0|
|A-MCAU_KI1803-133        |      14|     0|
|A-MCAU_KI1803-134_SID075 |      11|     0|
|A-MCAU_KI1803-135_SID077 |      14|     0|
|A-MCAU_KI1803-136        |      14|     0|
|A-MCAU_KI1803-137_SID055 |       8|     0|
|A-MCAU_KI1803-138_SID078 |      14|     0|
|A-MCAU_KI1803-139        |      12|     0|
|A-MCAU_KI1803-140_SID079 |       9|     0|
|A-MCAU_KI1803-141        |      16|     0|
|A-MCAU_KI1803-142        |      13|     0|
|A-MCAU_KI1803-143_SID091 |      12|     0|
|A-MCAU_KI1803-144        |      10|     0|
|A-MCAU_KI1803-145a_SID080|      10|     0|
|A-MCAU_KI1803-145b       |      10|     0|
|A-MCAU_KI1803-146        |      49|     0|
|A-MCAU_KI1803-147        |      15|     0|
|A-MCAU_KI1803-148        |      16|     0|
|A-MCAU_KI1803-149_SID081 |      14|     0|
|A-MCAU_KI1803-150        |       9|     0|
|A-MCAU_KI1803-151_SID082 |      21|     0|
|A-MCAU_KI1803-152_SID084 |      25|     0|
|A-MCAU_KI1803-153_SID085 |      12|     0|
|A-MCAU_KI1803-154        |      15|     0|
|A-MCAU_KI1803-155        |      13|     0|


## Rein_JB

|        file_name        |measures|labels|
|-------------------------|-------:|-----:|
|A-MCAU_RE1755-001_SID080 |      10|     0|
|A-MCAU_RE1755-002        |      13|     0|
|A-MCAU_RE1755-003        |      13|     0|
|A-MCAU_RE1755-004_SID046 |      16|     0|
|A-MCAU_RE1755-005_SID097 |      14|     0|
|A-MCAU_RE1755-006_SID069 |      15|     0|
|A-MCAU_RE1755-007_SID037 |      13|     0|
|A-MCAU_RE1755-008_SID096 |      23|     0|
|A-MCAU_RE1755-009_SID036 |      10|     0|
|A-MCAU_RE1755-010_SID011 |      14|     0|
|A-MCAU_RE1755-011_SID001 |      11|     0|
|A-MCAU_RE1755-012_SID002 |      13|     0|
|A-MCAU_RE1755-013_SID012 |      18|     0|
|A-MCAU_RE1755-014_SID021 |      16|     0|
|A-MCAU_RE1755-015_SID085 |      13|     0|
|A-MCAU_RE1755-016_SID029 |      14|     0|
|A-MCAU_RE1755-017_SID077 |      15|     0|
|A-MCAU_RE1755-018        |      26|     0|
|A-MCAU_RE1755-019_SID060 |      13|     0|
|A-MCAU_RE1755-020_SID087 |      26|     0|
|A-MCAU_RE1755-021        |      10|     0|
|A-MCAU_RE1755-022_SID039 |      11|     0|
|A-MCAU_RE1755-023_SID046 |      31|     0|
|A-MCAU_RE1755-024_SID088 |      10|     0|
|A-MCAU_RE1755-025        |      17|     0|
|A-MCAU_RE1755-026_SID026 |      13|     0|
|A-MCAU_RE1755-027_SID089 |       9|     0|
|A-MCAU_RE1755-028        |      22|     0|
|A-MCAU_RE1755-029_SID042 |      13|     0|
|A-MCAU_RE1755-030        |      12|     0|
|A-MCAU_RE1755-031_SID017 |      15|     0|
|A-MCAU_RE1755-032_SID091 |      12|     0|
|A-MCAU_RE1755-033_SID025 |      13|     0|
|A-MCAU_RE1755-034        |      10|     0|
|A-MCAU_RE1755-035_SID081 |      16|     0|
|A-MCAU_RE1755-036_SID086 |      14|     0|
|A-MCAU_RE1755-037_SID004 |      20|     0|
|A-MCAU_RE1755-038_SID005 |      18|     0|
|A-MCAU_RE1755-039        |       9|     0|
|A-MCAU_RE1755-040_SID003 |      12|     0|
|A-MCAU_RE1755-041_SID028 |      19|     0|
|A-MCAU_RE1755-042_SID066 |      28|     0|
|A-MCAU_RE1755-043_SID023 |      15|     0|
|A-MCAU_RE1755-044_SID072 |      14|     0|
|A-MCAU_RE1755-045        |      33|     0|
|A-MCAU_RE1755-046_SID059 |      13|     0|
|A-MCAU_RE1755-047_SID008 |      14|     0|
|A-MCAU_RE1755-048        |      19|     0|
|A-MCAU_RE1755-049        |      15|     0|
|A-MCAU_RE1755-050        |      11|     0|
|A-MCAU_RE1755-051_SID032 |       9|     0|
|A-MCAU_RE1755-052_SID073 |      19|     0|
|A-MCAU_RE1755-053_SID076 |       7|     0|
|A-MCAU_RE1755-054        |      13|     0|
|A-MCAU_RE1755-055_SID065 |      15|     0|
|A-MCAU_RE1755-056_SID054 |      13|     0|
|A-MCAU_RE1755-057        |      17|     0|
|A-MCAU_RE1755-058_SID006 |      14|     0|
|A-MCAU_RE1755-059_SID007 |      13|     0|
|A-MCAU_RE1755-060        |      18|     0|
|A-MCAU_RE1755-061        |      17|     0|
|A-MCAU_RE1755-062        |      13|     0|
|A-MCAU_RE1755-063_SID024 |      18|     0|
|A-MCAU_RE1755-064_SID068 |      10|     0|
|A-MCAU_RE1755-065        |      11|     0|
|A-MCAU_RE1755-066_SID090 |      10|     0|
|A-MCAU_RE1755-067        |      13|     0|
|A-MCAU_RE1755-068        |      16|     0|
|A-MCAU_RE1755-069_SID014 |      16|     0|
|A-MCAU_RE1755-070_SID009 |      11|     0|
|A-MCAU_RE1755-071_SID010 |      10|     0|
|A-MCAU_RE1755-072_SID013 |       9|     0|
|A-MCAU_RE1755-073        |      13|     0|
|A-MCAU_RE1755-074        |      25|     0|
|A-MCAU_RE1755-075_SID018 |      15|     0|
|A-MCAU_RE1755-076_SID082 |      22|     0|
|A-MCAU_RE1755-077_SID092 |      10|     0|
|A-MCAU_RE1755-078        |      19|     0|
|A-MCAU_RE1755-079        |      14|     0|
|A-MCAU_RE1755-080        |      15|     0|
|A-MCAU_RE1755-081_SID062 |      10|     0|
|A-MCAU_RE1755-082_SID015 |      15|     0|
|A-MCAU_RE1755-083_SID079 |      10|     0|
|A-MCAU_RE1755-084        |       9|     0|
|A-MCAU_RE1755-085_SID093 |      10|     0|
|A-MCAU_RE1755-086_SID016 |      11|     0|
|A-MCAU_RE1755-087_SID033 |      12|     0|
|A-MCAU_RE1755-088        |      24|     0|
|A-MCAU_RE1755-089        |      10|     0|
|A-MCAU_RE1755-090        |      13|     0|
|A-MCAU_RE1755-091        |      16|     0|
|A-MCAU_RE1755-092        |      14|     0|
|A-MCAU_RE1755-093_SID067 |      16|     0|
|A-MCAU_RE1755-094_SID019 |      19|     0|
|A-MCAU_RE1755-095        |      15|     0|
|A-MCAU_RE1755-096_SID078 |      18|     0|
|A-MCAU_RE1755-097_SID020 |      21|     0|
|A-MCAU_RE1755-098        |      14|     0|
|A-MCAU_RE1755-099        |      21|     0|
|A-MCAU_RE1755-100        |      25|     0|
|A-MCAU_RE1755-101        |      14|     0|
|A-MCAU_RE1755-102a_SID022|      10|     0|
|A-MCAU_RE1755-102b_SID070|      13|     0|
|A-MCAU_RE1755-103        |      15|     0|
|A-MCAU_RE1755-104_SID074 |      12|     0|
|A-MCAU_RE1755-105        |      22|     0|
|A-MCAU_RE1755-106_SID027 |      13|     0|
|A-MCAU_RE1755-107_SID055 |       8|     0|
|A-MCAU_RE1755-108        |      15|     0|
|A-MCAU_RE1755-109        |      16|     0|
|A-MCAU_RE1755-110        |      14|     0|
|A-MCAU_RE1755-111_SID043 |      13|     0|
|A-MCAU_RE1755-112        |      13|     0|
|A-MCAU_RE1755-113_SID057 |      36|     0|
|A-MCAU_RE1755-114        |      15|     0|
|A-MCAU_RE1755-115        |      19|     0|
|A-MCAU_RE1755-116        |      22|     0|
|A-MCAU_RE1755-117        |      16|     0|
|A-MCAU_RE1755-118_SID030 |      12|     0|
|A-MCAU_RE1755-119_SID038 |      25|     0|
|A-MCAU_RE1755-120        |      18|     0|
|A-MCAU_RE1755-121        |      16|     0|
|A-MCAU_RE1755-122_SID031 |      29|     0|
|A-MCAU_RE1755-123_SID041 |      16|     0|
|A-MCAU_RE1755-124        |      30|     0|
|A-MCAU_RE1755-125        |      20|     0|
|A-MCAU_RE1755-126_SID058 |      15|     0|
|A-MCAU_RE1755-127        |       9|     0|
|A-MCAU_RE1755-128        |      21|     0|
|A-MCAU_RE1755-129        |      24|     0|
|A-MCAU_RE1755-130_SID047 |      10|     0|
|A-MCAU_RE1755-131_SID095 |      13|     0|
|A-MCAU_RE1755-132_SID094 |      10|     0|
|A-MCAU_RE1755-133_SID034 |      78|     0|
|A-MCAU_RE1755-134_SID035 |      16|     0|
|A-MCAU_RE1755-135        |      10|     0|
|A-MCAU_RE1755-136_SID053 |      13|     0|
|A-MCAU_RE1755-137        |      17|     0|
|A-MCAU_RE1755-138_SID040 |      12|     0|
|A-MCAU_RE1755-139_SID083 |      13|     0|
|A-MCAU_RE1755-140_SID048 |      12|     0|
|A-MCAU_RE1755-141        |      13|     0|
|A-MCAU_RE1755-142        |       9|     0|
|A-MCAU_RE1755-143        |       7|     0|
|A-MCAU_RE1755-144        |      12|     0|
|A-MCAU_RE1755-145        |      13|     0|
|A-MCAU_RE1755-146_SID044 |      11|     0|
|A-MCAU_RE1755-147        |      13|     0|
|A-MCAU_RE1755-148        |      23|     0|
|A-MCAU_RE1755-149        |      14|     0|
|A-MCAU_RE1755-150        |      12|     0|
|A-MCAU_RE1755-151_SID045 |      26|     0|
|A-MCAU_RE1755-152        |      13|     0|
|A-MCAU_RE1755-153        |      38|     0|
|A-MCAU_RE1755-154        |      10|     0|
|A-MCAU_RE1755-155        |       8|     0|
|A-MCAU_RE1755-156        |      18|     0|
|A-MCAU_RE1755-157        |      19|     0|
|A-MCAU_RE1755-158        |       8|     0|
|A-MCAU_RE1755-159        |      15|     0|
|A-MCAU_RE1755-160_SID049 |      22|     0|
|A-MCAU_RE1755-161        |      18|     0|
|A-MCAU_RE1755-162_SID050 |      13|     0|
|A-MCAU_RE1755-163_SID051 |      26|     0|
|A-MCAU_RE1755-164_SID052 |      13|     0|
|A-MCAU_RE1755-165        |      13|     0|
|A-MCAU_RE1755-166_SID056 |      10|     0|
|A-MCAU_RE1755-167_SID075 |      13|     0|
|A-MCAU_RE1755-168        |       8|     0|
|A-MCAU_RE1755-169_SID061 |      14|     0|
|A-MCAU_RE1755-170_SID063 |      11|     0|
|A-MCAU_RE1755-171_SID064 |      20|     0|
|A-MCAU_RE1755-172        |      13|     0|
|A-MCAU_RE1755-173        |      11|     0|
|A-MCAU_RE1755-174        |      12|     0|
|A-MCAU_RE1755-175        |      32|     0|
|A-MCAU_RE1755-176        |       8|     0|
|A-MCAU_RE1755-177        |      17|     0|
|A-MCAU_RE1755-178        |      19|     0|
|A-MCAU_RE1755-179        |      13|     0|
|A-MCAU_RE1755-180        |      14|     0|
|A-MCAU_RE1755-181        |      20|     0|
|A-MCAU_RE1755-182_SID084 |      31|     0|
|A-MCAU_RE1755-183        |      12|     0|
|A-MCAU_RE1755-184        |      16|     0|
|A-MCAU_RE1755-185        |      21|     0|
|A-MCAU_RE1755-186        |       9|     0|
|A-MCAU_RE1755-187        |      13|     0|
|A-MCAU_RE1755-188        |      13|     0|
|A-MCAU_RE1755-189_SID071 |      10|     0|
|A-MCAU_RE1755-190        |       8|     0|
|A-MCAU_RE1755-191        |       9|     0|
|A-MCAU_RE1755-192        |      18|     0|
|A-MCAU_RE1755-193        |      17|     0|
|A-MCAU_RE1755-194        |      16|     0|
|A-MCAU_RE1755-195        |      14|     0|
|A-MCAU_RE1755-196        |       9|     0|
|A-MCAU_RE1755-197        |      57|     0|
|A-MCAU_RE1755-198        |      49|     0|
|A-MCAU_RE1755-199        |       9|     0|
|A-MCAU_RE1755-200        |      12|     0|
|A-MCAU_RE1755-201        |      10|     0|


## Schiorring

|                  file_name                  |measures|labels|
|---------------------------------------------|-------:|-----:|
|001_Ach!_Herre_from                          |      17|     0|
|002_Af_Adams_Fald_er_plat_forderv't          |      26|     0|
|003_Af_dybeﬅe_Nød_lader_os_til_Gud           |      22|     0|
|004_Af_dybeﬅe_Nød_raaber_jeg_til_dig         |      22|     0|
|005_Af_Høyheden_oprunden_er                  |      29|     0|
|006_Af_Kierlighed_min_Ven                    |      23|     0|
|007_Alleene_til_dig_Herre_Jeſu_Chriſt        |      28|     0|
|008_Alleeneﬅe_Gud_i_Himmerig                 |      22|     0|
|009_Bryd_Jeſu!_Bryd_det_Aag                  |      37|     0|
|010_Chriſtus_kom_ſelv_til_Jordans_Flod       |      30|     0|
|011_Den_lyse_Dag_forgangen_er                |      20|     0|
|012_Den_prægtig'_Soel_ſom_heele_Verden_glæder|      32|     0|
|013_Den_ſom_mig_føder_det_er_Gud_min_Herre   |      37|     0|
|014_Du_høye_Fryd_for_reene_Siele             |      29|     0|
|015_Eet_er_nødigt_dette_eene                 |      27|     0|
|016_Et_Barn_er_fød_i_Bethlehem               |      15|     0|
|017_Et_lidet_Barn_ſaa_lyſteligt              |      34|     0|
|018_Et_troefaſt_Hierte_o_Herre_min           |      22|     0|
|019_Fader_vor_udi_Himmerig                   |      25|     0|
|020_Fra_Himmelen_høyt_komme_vi_nu_her        |      17|     0|
|021_Friſk_op_min_Siel!_forſage_ey            |      26|     0|
|022_Fryd_dig_du_Chriſti_Brud                 |      23|     0|
|023_Gud_Fader_udi_Himmerig                   |      17|     0|
|024_Gud_give_vor_Konning                     |      30|     0|
|025_Guds_Godhed_ville_vi_priſe               |      23|     0|
|026_Guds_Søn_er_kommen_af_Himmelen_ned       |      22|     0|
|027_Helligſte_Jeſu_Helligheds_Kilde          |      32|     0|
|028_Herre_Chriſt!_Gud_Faders_eenbaarne_Søn   |      20|     0|
|029_Herre_Jeſu_Chriſt!_min_Frelſer_du        |      19|     0|
|030_Herre_Jeſu_Chriſt!_ſand_Menneſke         |      17|     0|
|031_En_anden_Melodie                         |      17|     0|
|032_Hielp_Gud_at_jeg_nu_kunde                |      20|     0|
|033_Hiertelig_mig_nu_længes                  |      24|     0|
|034_Hvad_kan_os_komme_til_for_Nød            |      22|     0|
|035_Hvad_min_Gud_vil_ſkee_mig_altiid         |      26|     0|
|036_Hvo_ikkun_lader_Herren_raade             |      19|     0|
|037_Hvo_fig_fortrøſte                        |      23|     0|
|038_Hvo_veed_hvor_nær_mig_er_min_Ende        |      19|     0|
|039_Hvor_got_er_det_i_Jeſu_Arme              |      39|     0|
|040_J_Jeſu_Navn_ſkal_ald_vor                 |      40|     0|
|041_Jeg_beder_dig_Fader_i_himmerig           |      23|     0|
|042_Jeg_beder_dig_min_Herre_og_Gud!          |      26|     0|
|043_Jeg_raaber_faſt_o_Herre!                 |      29|     0|
|044_Jeg_raaber_til_dig_o_Herre_Chriſt        |      28|     0|
|045_Jeg_takker_dig_ret_hiertelig             |      17|     0|
|046_Jeg_veed_et_evigt_Himmerig               |      17|     0|
|047_Jeg_vil_din_Priis_udsiunge               |      23|     0|
|048_Jeſu_Chriſt!_dig_takke_vi                |      48|     0|
|049_Jeſu!_din_ſøde_Foreening                 |      24|     0|
|050_Jeſu!_dine_dybe_Vunder_Den_brugelige_Mel |      27|     0|
|051_Jeſu!_dine_dybe_Vunder_Den_brugelige_Mel |      27|     0|
|052_Jeſu!_du_min_Glæde                       |      24|     0|
|053_Jeſu!_Gielens_lyſe_Dag                   |      33|     0|
|054_Jeſu!_ſøde_hukommelſe                    |      17|     0|
|055_Jeſus_Chriſtus_vor_Frelſermand           |      19|     0|
|056_Jeſus_er_mit_Haab_og_Trøſt               |      17|     0|
|057_Jeſus_er_mit_Lib_i_Live                  |      27|     0|
|058_Kom_Gud_Skaber_o_Hellig_Aand             |      17|     0|
|059_Kom_Hedningers_Frelſer_ſand              |      16|     0|
|060_Kom_o_kom!_du_Aand_ſom_giver             |      16|     0|
|061_Kommer_til_mig_ſagde_Guds_Søn            |      26|     0|
|062_Litaniet                                 |     396|     0|
|063_Litanie-_Det_mindre                      |      17|     0|
|064_Lover_den_Herre_deu_mægtige_Konge        |      13|     0|
|065_Marie_hun_er_en_Jomfrue_reen             |      20|     0|
|066_Med_Sorgen_og_Klagen_hold_Maade          |      17|     0|
|067_Min_Fader_fød_mig_til_dit_Billede        |      27|     0|
|068_Min_Siel_nu_lover_Herren                 |      38|     0|
|069_Mit_Haab_og_Trøſt_og_ald_Tilliid         |      26|     0|
|070_Naar_min_Tiid_og_Srund_er                |      22|     0|
|071_Naar_vi_i_ſtørſte_Nøden_ſtaae            |      17|     0|
|072_Naglet_til_et_Kors_paa_Jorden            |      24|     0|
|073_Raglet_til_u._En_anden_Melodie           |      24|     0|
|074_Nu_bede_vi_den_Hillig_Aand               |      27|     0|
|075_Nu_er_os_Gud_miſkundelig                 |      30|     0|
|076_Nu_hviler_Mark_og_Enge                   |      24|     0|
|077_Nu_vel_an!_vær_friſk_til_Mode            |      24|     0|
|078_D!_du_ftore_Seyer-Herre                  |      24|     0|
|079_D_Gud!_du_fromme_Gud!                    |      21|     0|
|080_D!_Gud_ſkee_Lov_til_evig_Tiid            |      15|     0|
|081_D!_Guds_Lam_u_ſkyldig                    |      23|     0|
|082_D_Jeſu!_du_er_min                        |      29|     0|
|083_D_Jeſu!_for_din_Pine                     |      15|     0|
|084_D_ſtore_Gud!_vi_love_dig                 |     212|     0|
|085_Dm_Himmeriges_Rige_ſaa_ville_vi_tale     |      29|     0|
|086_Dp!_alle_ſom_paa_Jorden_boer             |      19|     0|
|087_Dpløs_du_dog_min_Gud!_de_Baand           |      27|     0|
|088_Paa_dig_haaber_jeg_min_Herre_from        |      21|     0|
|089_Rind_nu_op_i_Jeſu_Ravn                   |      32|     0|
|090_See_Solens_ſkiønne_Lys_og_Pragt          |      24|     0|
|091_Siunge_vi_af_Hiertens_Grund              |      28|     0|
|092_Store_Gud!_ſom_dig_til_Ære               |      32|     0|
|093_Store_Prophete_med_himmelſke             |      16|     0|
|094_Søde_Jeſu!_vi_er'_her                    |      18|     0|
|095_Udi_din_ſtore_Vrede                      |      23|     0|
|096_Vi_takke_dig_o_Gud!_vor_Fnder            |      22|     0|
|097_Vi_troe_alleſammen_paa_cen_Gud_Himmels   |      59|     0|
|098_Vil_Gud_vor_Herre_ey_med_os_ſtaae        |      22|     0|
|099_Vor_Gud_haner_ſaa_ſaſt_en_Borg           |      26|     0|
|100_Vør_Herres_Jeſu_Chriſti_Fred             |      29|     0|
|101_Vor_Jeſus_kan_ey_noget_Herberg           |      25|     0|
|102_Vreden_din_afvend_Herre_Gud!             |      22|     0|


## Zinck_BF

|        file_name        |measures|labels|
|-------------------------|-------:|-----:|
|A-MCAU_ZI1785-001_SID039 |      10|     0|
|A-MCAU_ZI1785-002a_SID008|      15|     0|
|A-MCAU_ZI1785-002b       |      14|     0|
|A-MCAU_ZI1785-002c       |      14|     0|
|A-MCAU_ZI1785-003_SID092 |      10|     0|
|A-MCAU_ZI1785-004_SID032 |       9|     0|
|A-MCAU_ZI1785-005_SID006 |      14|     0|
|A-MCAU_ZI1785-006_SID047 |      11|     0|
|A-MCAU_ZI1785-007_SID074 |      12|     0|
|A-MCAU_ZI1785-008        |      13|     0|
|A-MCAU_ZI1785-009_SID036 |      10|     0|
|A-MCAU_ZI1785-010a_SID048|       9|     0|
|A-MCAU_ZI1785-010b       |       9|     0|
|A-MCAU_ZI1785-011a       |      10|     0|
|A-MCAU_ZI1785-011b_SID080|      10|     0|
|A-MCAU_ZI1785-011c       |      11|     0|
|A-MCAU_ZI1785-012_SID086 |      14|     0|
|A-MCAU_ZI1785-013_SID091 |      15|     0|
|A-MCAU_ZI1785-014a       |      13|     0|
|A-MCAU_ZI1785-014b       |      12|     0|
|A-MCAU_ZI1785-015_SID066 |      14|     0|
|A-MCAU_ZI1785-016a_SID053|      13|     0|
|A-MCAU_ZI1785-016b       |      13|     0|
|A-MCAU_ZI1785-017_SID094 |      12|     0|
|A-MCAU_ZI1785-018_SID090 |      12|     0|
|A-MCAU_ZI1785-019_SID058 |      17|     0|
|A-MCAU_ZI1785-020_SID060 |      13|     0|
|A-MCAU_ZI1785-021_SID042 |      13|     0|
|A-MCAU_ZI1785-022        |      17|     0|
|A-MCAU_ZI1785-023_SID029 |      14|     0|
|A-MCAU_ZI1785-024_SID025 |      13|     0|
|A-MCAU_ZI1785-025_SID035 |      10|     0|
|A-MCAU_ZI1785-026_SID065 |      15|     0|
|A-MCAU_ZI1785-027a_SID018|      15|     0|
|A-MCAU_ZI1785-027b       |      11|     0|
|A-MCAU_ZI1785-027c       |      10|     0|
|A-MCAU_ZI1785-028a       |      10|     0|
|A-MCAU_ZI1785-028b_SID071|      10|     0|
|A-MCAU_ZI1785-029_SID072 |      14|     0|
|A-MCAU_ZI1785-030_SID031 |      29|     0|
|A-MCAU_ZI1785-031_SID088 |      10|     0|
|A-MCAU_ZI1785-032        |      11|     0|
|A-MCAU_ZI1785-033_SID012 |      18|     0|
|A-MCAU_ZI1785-034_SID055 |       8|     0|
|A-MCAU_ZI1785-035_SID015 |      15|     0|
|A-MCAU_ZI1785-036_SID026 |      13|     0|
|A-MCAU_ZI1785-037_SID083 |      13|     0|
|A-MCAU_ZI1785-038_SID057 |      23|     0|
|A-MCAU_ZI1785-039_SID054 |      13|     0|
|A-MCAU_ZI1785-040_SID073 |      19|     0|
|A-MCAU_ZI1785-041_SID020 |      20|     0|
|A-MCAU_ZI1785-042_SID093 |      10|     0|
|A-MCAU_ZI1785-043_SID014 |      16|     0|
|A-MCAU_ZI1785-044        |      14|     0|
|A-MCAU_ZI1785-045_SID004 |      13|     0|
|A-MCAU_ZI1785-046_SID084 |      25|     0|
|A-MCAU_ZI1785-047_SID096 |      23|     0|
|A-MCAU_ZI1785-048a       |      19|     0|
|A-MCAU_ZI1785-048b       |      19|     0|
|A-MCAU_ZI1785-049_SID045 |      25|     0|
|A-MCAU_ZI1785-050_SID030 |      11|     0|
|A-MCAU_ZI1785-051        |      17|     0|
|A-MCAU_ZI1785-052        |      20|     0|
|A-MCAU_ZI1785-053_SID034 |     104|     0|
|A-MCAU_ZI1785-054        |      14|     0|
|A-MCAU_ZI1785-055a_SID095|      15|     0|
|A-MCAU_ZI1785-055b       |      12|     0|
|A-MCAU_ZI1785-055c_SID097|      15|     0|
|A-MCAU_ZI1785-056_SID041 |      16|     0|
|A-MCAU_ZI1785-057_SID081 |      16|     0|
|A-MCAU_ZI1785-058        |      16|     0|
|A-MCAU_ZI1785-059a_SID076|       7|     0|
|A-MCAU_ZI1785-059b       |       7|     0|
|A-MCAU_ZI1785-060_SID069 |      15|     0|
|A-MCAU_ZI1785-061        |       9|     0|
|A-MCAU_ZI1785-062        |      12|     0|
|A-MCAU_ZI1785-063        |      17|     0|
|A-MCAU_ZI1785-064        |      12|     0|
|A-MCAU_ZI1785-065a_SID077|      15|     0|
|A-MCAU_ZI1785-065b_SID017|      15|     0|
|A-MCAU_ZI1785-066_SID023 |      15|     0|
|A-MCAU_ZI1785-067a       |      10|     0|
|A-MCAU_ZI1785-067b_SID024|      10|     0|
|A-MCAU_ZI1785-068_SID059 |      13|     0|
|A-MCAU_ZI1785-069_SID007 |      13|     0|
|A-MCAU_ZI1785-070_SID002 |      13|     0|
|A-MCAU_ZI1785-071a_SID050|      13|     0|
|A-MCAU_ZI1785-071b       |      13|     0|
|A-MCAU_ZI1785-072        |      11|     0|
|A-MCAU_ZI1785-073_SID037 |      13|     0|
|A-MCAU_ZI1785-074        |      14|     0|
|A-MCAU_ZI1785-075_SID043 |      13|     0|
|A-MCAU_ZI1785-076a       |       8|     0|
|A-MCAU_ZI1785-076b       |       9|     0|
|A-MCAU_ZI1785-077_SID019 |      19|     0|
|A-MCAU_ZI1785-078a       |      13|     0|
|A-MCAU_ZI1785-078b       |      13|     0|
|A-MCAU_ZI1785-078c       |      13|     0|
|A-MCAU_ZI1785-079a       |      12|     0|
|A-MCAU_ZI1785-079b       |      13|     0|
|A-MCAU_ZI1785-080_SID062 |      10|     0|
|A-MCAU_ZI1785-081_SID078 |      13|     0|
|A-MCAU_ZI1785-082a       |       9|     0|
|A-MCAU_ZI1785-082b_SID089|       9|     0|
|A-MCAU_ZI1785-083_SID038 |      25|     0|
|A-MCAU_ZI1785-084_SID082 |      23|     0|
|A-MCAU_ZI1785-085_SID013 |       9|     0|
|A-MCAU_ZI1785-086_SID061 |      13|     0|
|A-MCAU_ZI1785-087        |       7|     0|
|A-MCAU_ZI1785-088_SID051 |      25|     0|
|A-MCAU_ZI1785-089_SID067 |      17|     0|
|A-MCAU_ZI1785-090_SID010 |      11|     0|
|A-MCAU_ZI1785-091a_SID044|      12|     0|
|A-MCAU_ZI1785-091b       |      11|     0|
|A-MCAU_ZI1785-092_SID011 |      14|     0|
|A-MCAU_ZI1785-093        |      13|     0|
|A-MCAU_ZI1785-094_SID009 |      11|     0|
|A-MCAU_ZI1785-095_SID001 |      11|     0|
|A-MCAU_ZI1785-096_SID052 |      14|     0|
|A-MCAU_ZI1785-097_SID046 |      15|     0|
|A-MCAU_ZI1785-098_SID028 |      18|     0|
|A-MCAU_ZI1785-099_SID016 |      12|     0|
|A-MCAU_ZI1785-100_SID033 |      12|     0|
|A-MCAU_ZI1785-101_SID075 |      13|     0|
|A-MCAU_ZI1785-102        |      11|     0|
|A-MCAU_ZI1785-103        |      10|     0|
|A-MCAU_ZI1785-104        |      14|     0|
|A-MCAU_ZI1785-105_SID085 |      13|     0|
|A-MCAU_ZI1785-106        |      12|     0|
|A-MCAU_ZI1785-107        |      14|     0|
|A-MCAU_ZI1785-108_SID068 |      10|     0|
|A-MCAU_ZI1785-109        |      16|     0|
|A-MCAU_ZI1785-110_SID021 |      15|     0|
|A-MCAU_ZI1785-111_SID064 |      21|     0|
|A-MCAU_ZI1785-112_SID005 |      17|     0|
|A-MCAU_ZI1785-113        |      16|     0|
|A-MCAU_ZI1785-114_SID022 |      10|     0|
|A-MCAU_ZI1785-115_SID027 |      13|     0|
|A-MCAU_ZI1785-116_SID049 |      22|     0|
|A-MCAU_ZI1785-117_SID063 |      11|     0|
|A-MCAU_ZI1785-118        |      12|     0|
|A-MCAU_ZI1785-119a_SID040|      12|     0|
|A-MCAU_ZI1785-119b       |      13|     0|
|A-MCAU_ZI1785-120_SID056 |      10|     0|
|A-MCAU_ZI1785-121        |      11|     0|
|A-MCAU_ZI1785-122        |      17|     0|
|A-MCAU_ZI1785-123        |      48|     0|
|A-MCAU_ZI1785-124        |      14|     0|
|A-MCAU_ZI1785-125        |      17|     0|
|A-MCAU_ZI1785-126        |      12|     0|
|A-MCAU_ZI1785-127_SID003 |      12|     0|
|A-MCAU_ZI1785-128_SID079 |      10|     0|
|A-MCAU_ZI1785-129        |      15|     0|
|A-MCAU_ZI1785-130        |      19|     0|
|A-MCAU_ZI1785-131        |      10|     0|
|A-MCAU_ZI1785-132        |      10|     0|
|A-MCAU_ZI1785-133        |       9|     0|
|A-MCAU_ZI1785-134_SID070 |      13|     0|
|A-MCAU_ZI1785-135        |      21|     0|
|A-MCAU_ZI1785-136_SID087 |      17|     0|
|A-MCAU_ZI1785-137        |     621|     0|
|A-MCAU_ZI1785-138        |     597|     0|
