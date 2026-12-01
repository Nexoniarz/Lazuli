#!/usr/bin/env bash
# Lazuli test suite.
#   tests/run/*.lzu   must compile and print exactly what is in the matching .out file
#                    (files without `fn main` are modules or helpers and are skipped;
#                     a matching .in file is fed to the program as its input)
#   tests/fail/*.lzu and tests/new/fail/*.lzu   must fail; the first line is "// expect: <text that must appear in the error>"
#   the same programs built with -g -O0, and a library loaded by a C program (tests/shared.sh)
#   MEMCHECK=1 tests/run.sh   also runs every program under valgrind: no leaks, no bad memory access
set -u
cd "$(dirname "$0")"
LAZULI=${LAZULI:-../build/lazuli}
LAZULI="$(cd "$(dirname "$LAZULI")" && pwd)/$(basename "$LAZULI")"       # tests/shared.sh runs from another folder
LAZULI_ROOT="$(cd .. && pwd)"
export LAZULI_RT=${LAZULI_RT:-$PWD/../runtime/lazuli_rt.c}
pass=0; failed=0
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

# a test named x.x86_64.lzu or x.arm64.lzu is for that processor only (inline asm)
case "$(uname -m)" in aarch64|arm64) arch=arm64 ;; *) arch=x86_64 ;; esac
other_arch() {  # file -> true if it is for another processor, or needs Rust tools this machine doesn't have
    case "$1" in
        *.x86_64.lzu) [ $arch != x86_64 ] ;;
        *.arm64.lzu) [ $arch != arm64 ] ;;
        *.rust.lzu) ! command -v cargo > /dev/null 2>&1 || [ "${OS:-}" = Windows_NT ] ;;
        *.cbindgen.lzu) ! command -v cargo > /dev/null 2>&1 || ! command -v cbindgen > /dev/null 2>&1 || [ "${OS:-}" = Windows_NT ] ;;
        *) false ;;
    esac
}

for f in run/*.lzu new/*.lzu; do
    grep -q "^fn main" "$f" || continue
    other_arch "$f" && continue
    want="${f%.lzu}.out"
    input="${f%.lzu}.in"
    [ -f "$input" ] || input=/dev/null
    got=$("$LAZULI" run "$f" < "$input" 2>&1 | tr -d '\r')   # Windows ends lines with \r\n
    if [ "$got" != "$(tr -d '\r' < "$want")" ]; then
        failed=$((failed + 1))
        echo "FAIL $f"
        diff <(echo "$got") "$want" | head -20
        continue
    fi
    if [ "${MEMCHECK:-0}" = 1 ]; then
        exe="$tmp/$(basename "${f%.lzu}")"
        "$LAZULI" build "$f" -o "$exe" >/dev/null 2>&1
        valgrind -q --leak-check=full --errors-for-leak-kinds=all --error-exitcode=99 "$exe" < "$input" >/dev/null 2>"$tmp/vg"
        if [ $? -eq 99 ]; then  # (other exit codes are the program's own)
            failed=$((failed + 1))
            echo "MEMCHECK FAIL $f"
            head -20 "$tmp/vg"
            continue
        fi
    fi
    pass=$((pass + 1))
done

# every "// expect: ..." line at the top of the file must be in what the compiler said (the error, its help: line, ...)
expects_met() {  # file, output -> true if all its expect lines are there; $expect is the first one missing
    local line
    while IFS= read -r line; do
        case "$line" in "// expect: "*) ;; *) break ;; esac
        expect=${line#// expect: }
        [[ "$2" == *"$expect"* ]] || return 1
    done < "$1"
    return 0
}

for f in fail/*.lzu new/fail/*.lzu; do
    got=$("$LAZULI" run "$f" < /dev/null 2>&1)
    status=$?
    got=$(echo "$got" | tr -d '\r')
    if [ $status -ne 0 ] && expects_met "$f" "$got"; then
        pass=$((pass + 1))
    else
        failed=$((failed + 1))
        echo "FAIL $f (wanted: $expect)"
        echo "$got" | head -5
    fi
done

# the commands around the compiler: lazuli test, the chain of calls, lazuli fmt, a lazuli.toml project
check_tool() {   # name, what it printed, the file with what it should print
    if [ "$2" == "$(tr -d '\r' < "$3")" ]; then
        pass=$((pass + 1))
    else
        failed=$((failed + 1))
        echo "FAIL $1"
        diff <(echo "$2") "$3" | head -20
    fi
}
check_tool "lazuli test" "$(cd tool && "$LAZULI" test test_blocks.lzu 2>&1 | tr -d '\r')" tool/test_blocks.out
check_tool "the chain of calls" "$(cd tool && "$LAZULI" run trace.lzu 2>&1 | tr -d '\r')" tool/trace.out
cp tool/fmt_in.lzu "$tmp/fmt.lzu"
"$LAZULI" fmt "$tmp/fmt.lzu"
check_tool "lazuli fmt" "$(cat "$tmp/fmt.lzu")" tool/fmt_out.lzu
check_tool "lazuli fmt (again)" "$("$LAZULI" fmt --check tool/fmt_out.lzu 2>&1)" /dev/null
check_tool "lazuli.toml" "$(cd tool/project && "$LAZULI" run 2>&1 | tr -d '\r')" tool/project/expected.out
(cd "$tmp" && "$LAZULI" new newproj > /dev/null 2>&1)
check_tool "lazuli new" "$(cd "$tmp/newproj" && "$LAZULI" run 2>&1 | tr -d '\r')" <(echo "Hello from newproj!")

# the same programs with debug info (-g -O0): the metadata has to be valid for every kind of thing a program has
for f in new/enums.lzu new/generics.lzu run/basics.lzu run/methods_basic.lzu run/maps.lzu run/errors.lzu \
         run/defer.lzu run/c_structs.lzu run/memory.lzu; do
    input="${f%.lzu}.in"
    [ -f "$input" ] || input=/dev/null
    if "$LAZULI" build "$f" -g -O0 -o "$tmp/progg" > "$tmp/err" 2>&1 && [ "$("$tmp/progg" < "$input" 2>&1 | tr -d '\r')" == "$(tr -d '\r' < "${f%.lzu}.out")" ]; then
        pass=$((pass + 1))
    else
        failed=$((failed + 1))
        echo "FAIL (-g) $f"
        head -3 "$tmp/err"
    fi
done

# a library a C program loads (lazuli build --shared); the test's host uses dlopen and -rdynamic, so not on Windows
# (there a DLL can't call functions of the program that loads it without an import library)
case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) skip_shared=1 ;; *) skip_shared=0 ;; esac
if [ $skip_shared = 1 ]; then
    :
elif LAZULI="$LAZULI" ./shared.sh > "$tmp/shared.out" 2>&1; then
    pass=$((pass + 1))
else
    failed=$((failed + 1))
    echo "FAIL shared.sh"
    head -5 "$tmp/shared.out"
fi

# the runtime carried inside the compiler are the files as they are now
"$LAZULI_ROOT/bootstrap/pack.sh" "$LAZULI" "$tmp/embedded.lzu" 2>/dev/null
if cmp -s "$tmp/embedded.lzu" "$LAZULI_ROOT/src/embedded.lzu"; then
    pass=$((pass + 1))
else
    failed=$((failed + 1))
    echo "FAIL src/embedded.lzu is out of date (run bootstrap/build.sh)"
fi

# the language server, talked to the way an editor does
if command -v python3 > /dev/null 2>&1; then
    if LAZULI="$LAZULI" python3 lsp_test.py > "$tmp/lsp.out" 2>&1; then
        pass=$((pass + 1))
    else
        failed=$((failed + 1))
        echo "FAIL lsp_test.py"
        grep FAIL "$tmp/lsp.out" | head -5
    fi
fi

echo "$pass passed, $failed failed"
[ $failed -eq 0 ]
