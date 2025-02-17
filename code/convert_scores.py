#!/usr/bin/env python
# coding: utf-8
"""Script to convert the MSCX files of all sub-corpora to MEI and MusicXML.
In its current state, the script requires that the repositories of the sub-corpora are clean and that they do not
already have a branch of the same name as the working branch (default: "conversion").
When the file is executed, it assumes to be located in a folder at the top level of a full recursive clone of
https://github.com/Chorale-Corpus/data

Requirements: A working installation of MuseScore 4 (for MEI support), and:

    pip install ms3
"""

import os
import subprocess
from typing import Iterable

import git

def get_repo_object(path, assert_clean=True) -> git.Repo:
    repo = git.Repo(path)
    if assert_clean:
        assert not repo.is_dirty(), f"Repository {repo} is dirty."
    return repo

def create_branch(repo, branch_name):
    """This function will fail (on purpose) if the repo already has a branch of the same name."""
    repo.git.checkout("main")
    try:
        repo.git.checkout("-b", branch_name)
    except Exception as e:
        print(f"Branch creation on {repo!r} failed with {e!r}")

def execute_ms3_convert(
        *args,
):
    try:
        subprocess.call(["ms3", "convert", *args])
    except Exception as e:
        print(f"Conversion failed with {e!r}")

def ms3_convert(
        musescore_cmd: str,
        input_dir: str,
        output_dir: str,
        format: str,
) -> str:
    """Assembles the parameters for ms3 convert and returns the executed command as a string (but containing relative
    paths rather than the absolute ones passed to the command)."""
    parameters = [
        "-m", musescore_cmd,
        "-d", os.path.join(output_dir, input_dir),
        "-o", os.path.join(output_dir, format),
        "--format", format.lower()
    ]
    print_parameters = [
        "ms3 convert",
        "-m", musescore_cmd,
        "-d", input_dir,
        "-o", format,
        "--format", format.lower()
    ]
    execute_ms3_convert(*parameters)
    return " ".join(print_parameters)




def convert_subcorpus_on_branch(
        git_path: str,
        working_branch: str,
        musescore_cmd: str,
        input_dirs: str | Iterable[str],
        formats: str | Iterable[str],
):
    """
    Convert all scores in the input directories to the specified formats.

    Args:
        git_path: Path to the git repository.
        working_branch: Name of the branch to work on.
        musescore_cmd: Path to the MuseScore executable.
        input_dirs: One or several input directories relative to the git_path.
        formats: One or several formats to convert to.
    """
    repo = get_repo_object(git_path, assert_clean=True)
    create_branch(repo, working_branch)
    repo.git.checkout(working_branch)
    if isinstance(formats, str):
        formats = [formats]
    mscore_version = subprocess.check_output([musescore_cmd, "--version"], text=True).split(" ")[-1]
    ms3_version = subprocess.check_output(["ms3", "--version"], text=True).strip()
    if isinstance(input_dirs, str):
        input_dirs = [input_dirs]
    for format in formats:
        cmds = []
        for input_dir in input_dirs:
            cmds.append(
                ms3_convert(
                    musescore_cmd=musescore_cmd,
                    input_dir=input_dir,
                    output_dir=git_path,
                    format=format,
                )
            )
        repo.git.add(".")
        commit_msg = f"converts MSCX to {format} using ms3 {ms3_version} and MuseScore {mscore_version}\n\n"
        commit_msg += "\n".join(cmds)
        repo.git.commit("-m", commit_msg)



def main(
        meta_corpus_path: str,
        working_branch: str,
        musescore_cmd: str,
        formats: str | Iterable[str],
        input_paths: dict[str, str|Iterable[str]],
):
    """Do the thing."""
    meta_corpus_path = os.path.abspath(meta_corpus_path)
    for subcorpus, subdirs in input_paths.items():
        output_dir = os.path.join(meta_corpus_path, subcorpus)
        convert_subcorpus_on_branch(
            git_path=output_dir,
            working_branch=working_branch,
            musescore_cmd=musescore_cmd,
            input_dirs=subdirs,
            formats=formats,
        )


def run(path: str):
    """Set up the desired parameters for the conversion."""
    working_branch = "conversion"
    musescore_cmd = "mscore" # set this to your MuseScore 4 executable
    formats = ["MEI", "musicXML"]
    input_paths = {
        "Apel_GC": "1832_VollständigesChoralbuch/Analysis-MusiCAU",
        "Bach_JS": "389_chorale_settings/vocal_parts_only/MS3",
        "Goudimel_C": "MS3",
        "Kittel_JC": ["1803_VierstimmigeChoräle/Analysis-MusiCAU", "MultibassChorales/MS3"],
        "Rein_JB": "1755_VierstimmigChoralbuch/Analysis-MusiCAU",
        "Schiorring": "MS3",
        "Zinck_BF": "1785_VollständigeSammlung/Analysis-MusiCAU",
    }
    main(
        meta_corpus_path=path,
        working_branch=working_branch,
        musescore_cmd=musescore_cmd,
        formats=formats,
        input_paths=input_paths
    )



if __name__ == "__main__":
    this_file = os.path.abspath(__file__)
    path = os.path.abspath(
        os.path.join(
            os.path.dirname(this_file),
            ".."
        )
    )
    run(path)
