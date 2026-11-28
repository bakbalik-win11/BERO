#!/usr/bin/env python3
"""BERO repository integrity checks.

Checks:
1. Relative Markdown links resolve to an existing file or directory in the repository.
2. Every YAML/YML file parses as a YAML document. ESPHome custom tags such as
   !secret and !include are accepted as opaque scalar/sequence/mapping values.

This is a static repository check. It does not compile ESPHome firmware, verify
external URLs, validate Markdown heading anchors, or prove hardware behavior.
"""
from __future__ import annotations

import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml
from markdown_it import MarkdownIt
from yaml.constructor import ConstructorError
from yaml.nodes import MappingNode, ScalarNode, SequenceNode

ROOT = Path(__file__).resolve().parents[1]


class BeroYamlLoader(yaml.SafeLoader):
    """Safe YAML loader that tolerates ESPHome's application-specific tags."""


def construct_opaque_tag(loader: BeroYamlLoader, tag_suffix: str, node):
    """Keep unknown ESPHome tags as their underlying YAML value."""
    if isinstance(node, ScalarNode):
        return loader.construct_scalar(node)
    if isinstance(node, SequenceNode):
        return loader.construct_sequence(node, deep=True)
    if isinstance(node, MappingNode):
        return loader.construct_mapping(node, deep=True)
    raise ConstructorError(None, None, f"Unsupported tagged YAML node: {tag_suffix}", node.start_mark)


def construct_unique_mapping(loader: BeroYamlLoader, node: MappingNode, deep: bool = False):
    """Reject duplicate explicit keys while preserving valid YAML merge semantics."""
    explicit_keys = set()
    for key_node, _ in node.value:
        # A merge key injects inherited entries. Repeated inherited keys and an
        # explicit override are valid YAML semantics, not duplicate declarations.
        if key_node.tag == "tag:yaml.org,2002:merge":
            continue
        key = loader.construct_object(key_node, deep=deep)
        try:
            duplicate = key in explicit_keys
            explicit_keys.add(key)
        except TypeError as exc:
            raise ConstructorError("while constructing a mapping", node.start_mark,
                                   "found an unhashable mapping key", key_node.start_mark) from exc
        if duplicate:
            raise ConstructorError("while constructing a mapping", node.start_mark,
                                   f"duplicate key {key!r}", key_node.start_mark)

    loader.flatten_mapping(node)
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        try:
            result[key] = loader.construct_object(value_node, deep=deep)
        except TypeError as exc:
            raise ConstructorError("while constructing a mapping", node.start_mark,
                                   "found an unhashable mapping key", key_node.start_mark) from exc
    return result


BeroYamlLoader.add_multi_constructor(None, construct_opaque_tag)
BeroYamlLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, construct_unique_mapping)


def markdown_destinations(text: str):
    parser = MarkdownIt("gfm-like").disable("linkify")
    for token in parser.parse(text):
        if token.type != "inline" or not token.children:
            continue
        for child in token.children:
            if child.type in {"link_open", "image"}:
                href = child.attrGet("href") or child.attrGet("src")
                if href:
                    yield href


def check_markdown_links():
    markdown_files = sorted(
        p for p in ROOT.rglob("*.md")
        if ".git" not in p.parts and p.is_file()
    )
    errors = []
    checked_links = 0

    for source in markdown_files:
        try:
            content = source.read_text(encoding="utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"{source.relative_to(ROOT)}: UTF-8 decode error: {exc}")
            continue

        for href in markdown_destinations(content):
            parts = urlsplit(href.strip())
            if not parts.path or parts.scheme or parts.netloc:
                continue
            checked_links += 1
            target_path = unquote(parts.path)
            if target_path.startswith("/"):
                target = ROOT / target_path.lstrip("/")
            else:
                target = source.parent / target_path

            try:
                target.resolve().relative_to(ROOT.resolve())
            except ValueError:
                errors.append(
                    f"{source.relative_to(ROOT)}: link escapes repository root: {href}"
                )
                continue

            if not target.exists():
                errors.append(
                    f"{source.relative_to(ROOT)}: missing relative link: {href} "
                    f"(resolved to {target.relative_to(ROOT)})"
                )

    return len(markdown_files), checked_links, errors


def check_yaml_files():
    yaml_files = sorted(
        p for pattern in ("*.yaml", "*.yml")
        for p in ROOT.rglob(pattern)
        if ".git" not in p.parts and p.is_file()
    )
    errors = []

    for path in yaml_files:
        try:
            content = path.read_text(encoding="utf-8")
            documents = list(yaml.load_all(content, Loader=BeroYamlLoader))
            if not documents or all(doc is None for doc in documents):
                errors.append(f"{path.relative_to(ROOT)}: empty YAML document")
            elif any(doc is not None and not isinstance(doc, dict) for doc in documents):
                errors.append(f"{path.relative_to(ROOT)}: top-level YAML document must be a mapping")
        except (UnicodeDecodeError, yaml.YAMLError, ValueError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: YAML parse error: {exc}")

    return len(yaml_files), errors


def main() -> int:
    md_count, link_count, md_errors = check_markdown_links()
    yaml_count, yaml_errors = check_yaml_files()

    print(f"Markdown files checked: {md_count}")
    print(f"Relative Markdown links checked: {link_count}")
    print(f"YAML files parsed: {yaml_count}")

    all_errors = md_errors + yaml_errors
    if all_errors:
        print(f"\nFAIL: {len(all_errors)} issue(s) found:")
        for error in all_errors:
            print(f"- {error}")
        return 1

    print("PASS: repository Markdown links and YAML syntax are valid.")
    print("Scope: local relative links and YAML syntax only; no ESPHome build or hardware test.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
