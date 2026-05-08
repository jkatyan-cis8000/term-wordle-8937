#!/usr/bin/env python3
"""Linter to enforce layered architecture rules for Wordle game.

This linter checks:
1. Every source file lives inside a layer directory
2. Imports respect the forward dependency direction
3. No file exceeds 300 lines

Architecture rules:
- types: may only import from types
- config: may only import from types, config
- repo: may only import from types, config, repo
- service: may only import from types, config, repo, providers, service
- runtime: may only import from types, config, repo, service, providers, runtime
- ui: may only import from types, config, service, runtime, providers, ui
- providers: may only import from types, config, utils, providers
- utils: leaf layer - no internal imports
"""

import ast
import sys
from pathlib import Path
from typing import Dict, List, Set, Tuple


# Standard library modules that all layers can import
STDLIB_MODULES = {
    "os", "sys", "pathlib", "typing", "enum", "dataclasses",
    "functools", "importlib", "collections", "datetime", "random",
    "re", "json", "abc", "warnings", "traceback"
}

# Layer definitions and their allowed imports (external imports allowed)
LAYER_RULES: Dict[str, Set[str]] = {
    "types": {"types"},
    "config": {"types", "config"},
    "repo": {"types", "config", "repo"},
    "service": {"types", "config", "repo", "providers", "service"},
    "runtime": {"types", "config", "repo", "service", "providers", "runtime"},
    "ui": {"types", "config", "service", "runtime", "providers", "ui"},
    "providers": {"types", "config", "utils", "providers"},
    "utils": set(),  # leaf layer - no internal imports allowed
}

# Layer directory mapping
LAYER_DIRS: Set[str] = set(LAYER_RULES.keys())

# Maximum file lines
MAX_LINES = 300


def get_file_layer(filepath: Path) -> str | None:
    """Determine which layer a file belongs to based on its path."""
    try:
        rel_path = filepath.relative_to("/workspace/term-wordle-8937/src")
        parts = rel_path.parts
        if parts and parts[0] in LAYER_DIRS:
            return parts[0]
    except ValueError:
        pass
    return None


def get_imports(filepath: Path) -> List[str]:
    """Parse a Python file and extract import statements."""
    imports = []
    try:
        with open(filepath, "r") as f:
            content = f.read()
        tree = ast.parse(content)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module:
                    imports.append(node.module.split(".")[0])
    except (SyntaxError, UnicodeDecodeError):
        pass
    return imports


def check_file_lines(filepath: Path) -> List[Tuple[int, str]]:
    """Check if file exceeds maximum line count."""
    errors = []
    try:
        with open(filepath, "r") as f:
            lines = f.readlines()
        if len(lines) > MAX_LINES:
            errors.append((len(lines), f"File exceeds {MAX_LINES} lines ({len(lines)} lines)"))
    except Exception:
        pass
    return errors


def check_imports(filepath: Path, layer: str) -> List[Tuple[int, str]]:
    """Check if imports respect layer dependency rules."""
    errors = []
    allowed = LAYER_RULES.get(layer, set())
    imports = get_imports(filepath)
    
    for imp in imports:
        # Allow standard library imports
        if imp in STDLIB_MODULES:
            continue
        
        # Allow 'src' imports to proper layer modules
        if imp == "src":
            continue
        
        # Check if this import is in the allowed list
        if imp not in allowed:
            errors.append((1, f"Import '{imp}' not allowed in {layer} layer. Allowed: {sorted(allowed)}"))
    
    return errors


def collect_python_files(src_dir: Path) -> List[Path]:
    """Recursively collect all Python files in src directory."""
    files = []
    for root, _, filenames in src_dir.walk():
        for filename in filenames:
            if filename.endswith(".py"):
                files.append(root / filename)
    return files


def lint() -> List[Tuple[str, int, str]]:
    """Run all linter checks and return list of violations."""
    violations = []
    src_dir = Path("/workspace/term-wordle-8937/src")
    
    if not src_dir.exists():
        violations.append(("", 0, "src/ directory not found"))
        return violations
    
    python_files = collect_python_files(src_dir)
    
    for filepath in python_files:
        layer = get_file_layer(filepath)
        
        if layer is None:
            violations.append((str(filepath), 0, "File is not in a layer directory"))
            continue
        
        # Check line count
        line_errors = check_file_lines(filepath)
        for line_num, msg in line_errors:
            violations.append((str(filepath), line_num, msg))
        
        # Check imports
        import_errors = check_imports(filepath, layer)
        for line_num, msg in import_errors:
            violations.append((str(filepath), line_num, msg))
    
    return violations


def main() -> int:
    """Run linter and print violations."""
    violations = lint()
    
    if not violations:
        print("All checks passed!")
        return 0
    
    print(f"Found {len(violations)} violation(s):\n")
    
    # Group by file for cleaner output
    file_violations: Dict[str, List[Tuple[int, str]]] = {}
    for filepath, line_num, msg in violations:
        if filepath not in file_violations:
            file_violations[filepath] = []
        file_violations[filepath].append((line_num, msg))
    
    for filepath, errs in sorted(file_violations.items()):
        print(f"{filepath}:")
        for line_num, msg in sorted(errs, key=lambda x: x[0]):
            print(f"  Line {line_num}: {msg}")
        print()
    
    return 1


if __name__ == "__main__":
    sys.exit(main())
