#!/usr/bin/env bash
set -eu

project_root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
build_dir=${1:-"$project_root/local_validation/latex_build"}
mkdir -p "$build_dir"

export TEXINPUTS="$project_root/manuscript/supporting_files:$project_root/manuscript/figures:"

cd "$project_root"
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error \
  -output-directory="$build_dir" manuscript/main.tex
pdflatex -interaction=nonstopmode -halt-on-error -file-line-error \
  -output-directory="$build_dir" manuscript/main.tex

