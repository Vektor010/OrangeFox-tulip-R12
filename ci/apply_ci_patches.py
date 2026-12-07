#!/usr/bin/env python3
"""Apply CI memory-safety patches to the synced OrangeFox tree."""
import pathlib
import sys


def patch_soong_env(build_dir: pathlib.Path) -> None:
    soong_go = build_dir / "build/soong/ui/build/soong.go"
    if not soong_go.is_file():
        print(f"WARN: {soong_go} not found; skipping GOMEMLIMIT patch")
        return

    src = soong_go.read_text(encoding="utf-8")
    if "GOMEMLIMIT" in src:
        print("Already patched: soong.go GOMEMLIMIT")
        return

    anchor = "\tinvocationEnv := make(map[string]string)\n"
    if anchor not in src:
        print("WARN: anchor not found in soong.go; skipping")
        return

    patch = (
        anchor
        + '\tfor _, k := range []string{"GOMEMLIMIT", "GOGC", "GOMAXPROCS"} {\n'
        + '\t\tif v := os.Getenv(k); v != "" {\n'
        + "\t\t\tinvocationEnv[k] = v\n"
        + "\t\t}\n"
        + "\t}\n"
    )
    soong_go.write_text(src.replace(anchor, patch, 1), encoding="utf-8")
    print("Patched build/soong/ui/build/soong.go with GOMEMLIMIT/GOGC/GOMAXPROCS pass-through")


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit(f"Usage: {sys.argv[0]} <BUILD_DIR>")
    patch_soong_env(pathlib.Path(sys.argv[1]).resolve())


if __name__ == "__main__":
    main()
