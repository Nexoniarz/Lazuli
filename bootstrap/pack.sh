#!/bin/sh
# Writes src/embedded.lzu: the runtime as text, so the compiler can carry it inside itself.
#   bootstrap/pack.sh <a Lazuli compiler> [out.lzu]
set -eu
cd "$(dirname "$0")/.."
LAZULI_RT=$PWD/runtime/lazuli_rt.c "$1" run tools/pack.lzu "${2:-src/embedded.lzu}" runtime/lazuli_rt.c
