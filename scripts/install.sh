#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"
SKILLS_SRC="${REPO_ROOT}/skills"

TARGET="agents"
CUSTOM_DIR=""
MODE="symlink"
DRY_RUN=false
UNINSTALL=false

usage() {
  cat <<'EOF'
Install or uninstall fde-pack skills into any Agent Skills compatible coding harness.

Usage:
  ./scripts/install.sh [options]

Options:
  --target <name>   Preset destination:
                      agents   -> ~/.agents/skills   (Antigravity, Codex, OpenCode) [default]
                      claude   -> ~/.claude/skills   (Claude Code)
                      cursor   -> ~/.cursor/skills   (Cursor)
                      gemini   -> ~/.gemini/skills   (Gemini CLI)
                      codex    -> ~/.codex/skills    (Codex direct path)
                      project  -> ./.agents/skills   (current working directory)
                      all      -> agents + claude + cursor + gemini
  --dir <path>      Custom destination skills directory (overrides --target)
  --mode <mode>     symlink (default) | copy
  --uninstall       Remove installed fde-* skills from destination(s)
  --dry-run         Print actions without making changes
  -h, --help        Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      TARGET="${2:-}"
      shift 2
      ;;
    --dir)
      CUSTOM_DIR="${2:-}"
      shift 2
      ;;
    --mode)
      MODE="${2:-}"
      shift 2
      ;;
    --uninstall)
      UNINSTALL=true
      shift
      ;;
    --dry-run)
      DRY_RUN=true
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

if [[ "${MODE}" != "symlink" && "${MODE}" != "copy" ]]; then
  echo "Invalid --mode '${MODE}'. Must be 'symlink' or 'copy'." >&2
  exit 1
fi

DEST_DIRS=()
if [[ -n "${CUSTOM_DIR}" ]]; then
  DEST_DIRS+=("${CUSTOM_DIR}")
else
  case "${TARGET}" in
    agents)  DEST_DIRS+=("${HOME}/.agents/skills") ;;
    claude)  DEST_DIRS+=("${HOME}/.claude/skills") ;;
    cursor)  DEST_DIRS+=("${HOME}/.cursor/skills") ;;
    gemini)  DEST_DIRS+=("${HOME}/.gemini/skills") ;;
    codex)   DEST_DIRS+=("${HOME}/.codex/skills") ;;
    project) DEST_DIRS+=("$(pwd)/.agents/skills") ;;
    all)
      DEST_DIRS+=(
        "${HOME}/.agents/skills"
        "${HOME}/.claude/skills"
        "${HOME}/.cursor/skills"
        "${HOME}/.gemini/skills"
      )
      ;;
    *)
      echo "Unknown --target '${TARGET}'." >&2
      usage >&2
      exit 1
      ;;
  esac
fi

install_into() {
  local dest_root="$1"
  echo "Target directory: ${dest_root}"
  if [[ "${DRY_RUN}" == false && "${UNINSTALL}" == false ]]; then
    mkdir -p "${dest_root}"
  fi

  for skill_path in "${SKILLS_SRC}"/fde-*; do
    [[ -d "${skill_path}" ]] || continue
    local skill_name
    skill_name="$(basename "${skill_path}")"
    local dest_path="${dest_root}/${skill_name}"

    if [[ "${UNINSTALL}" == true ]]; then
      if [[ -L "${dest_path}" || -d "${dest_path}" ]]; then
        if [[ "${DRY_RUN}" == true ]]; then
          echo "  [dry-run] rm -rf ${dest_path}"
        else
          rm -rf "${dest_path}"
          echo "  Removed ${dest_path}"
        fi
      else
        echo "  Skipped ${skill_name} (not present)"
      fi
      continue
    fi

    if [[ "${DRY_RUN}" == true ]]; then
      echo "  [dry-run] ${MODE} ${skill_path} -> ${dest_path}"
      continue
    fi

    rm -rf "${dest_path}"
    if [[ "${MODE}" == "symlink" ]]; then
      ln -s "${skill_path}" "${dest_path}"
      echo "  Linked  ${skill_name} -> ${dest_path}"
    else
      cp -R "${skill_path}" "${dest_path}"
      echo "  Copied  ${skill_name} -> ${dest_path}"
    fi
  done
}

for d in "${DEST_DIRS[@]}"; do
  install_into "${d}"
done

echo "Done."
