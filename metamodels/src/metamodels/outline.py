#!/usr/bin/env python3
"""Outlines of the metamodels: their concepts and relations, without the prose.

Each `<NAME>-METAMODEL.md` that has a section `## Concepts and relations` holds two tables there, the
concept table and the relation table. They are the source; `<NAME>-METAMODEL.outline.yaml` is generated
from them and never edited. SPEC-FORMAT.md (What the format asks of a metamodel) defines the tables.

    outline.py                   check every metamodel, then write every outline (nothing when one fails)
    outline.py --check           check every metamodel, and that every outline file is up to date
    outline.py --check FILE...   check these files only, write nothing; what points into another
                                 metamodel is a warning here, an error in a full run
    outline.py --headings FILE   list the anchors of FILE's headings
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SECTION = "Concepts and relations"
CONCEPT_COLUMNS = ["concept", "keyword", "specializes", "statuses"]
RELATION_COLUMNS = ["from", "relation", "to", "multiplicity", "kind"]
KINDS = ("containment", "association", "link")
ANY = "(any)"
# File name prefix -> the layer's slug on specy.ai (https://specy.ai/reference/<layer>/metamodel.md)
LAYERS = {
    "PRODUCT-REQ": "prd",
    "SYSTEM-REQ": "sysreq",
    "DOMAIN": "domain",
    "SOFTWARE-ARCHITECTURE": "architecture",
    "ENTERPRISE-ARCHITECTURE": "enterprise-architecture",
    "DATA-OPERATION": "data-operation",
}
MULTIPLICITY = re.compile(r"^(1|0\.\.1|0\.\.n|1\.\.n|\d+\.\.(\d+|n))$")
RELATION_NAME = re.compile(r"^[a-z][a-z0-9]*(-[a-z0-9]+)*$")
PLAIN = re.compile(r"^[A-Za-z][A-Za-z0-9 ._/&-]*$")
RESERVED = {"yes", "no", "on", "off", "true", "false", "null", "y", "n"}


def layer_of(path):
    stem = path.name[: -len("-METAMODEL.md")]
    return LAYERS.get(stem, stem.lower())


def plain_text(markdown):
    """A heading or a cell as a reader sees it: links by their text, no code spans, no emphasis."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", markdown)
    return re.sub(r"[`*]", "", text).strip()


def slug(heading):
    """The anchor GitHub and doctoc give a heading."""
    text = plain_text(heading).lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def headings(lines):
    """(line number, level, text, anchor) of every heading outside a code fence."""
    found, seen, fence = [], {}, None
    for number, line in enumerate(lines, 1):
        opening = re.match(r"^\s*(`{3,}|~{3,})", line)
        if opening:
            if fence is None:
                fence = opening.group(1)[0]
            elif opening.group(1)[0] == fence:
                fence = None
            continue
        if fence is not None:
            continue
        heading = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if not heading:
            continue
        anchor = slug(heading.group(2))
        count = seen.get(anchor, 0)
        seen[anchor] = count + 1
        found.append((number, len(heading.group(1)), heading.group(2), anchor if count == 0 else f"{anchor}-{count}"))
    return found


def cells(line):
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def table_after(lines, start, end, columns, problems, where):
    """The rows (line number, cells by column) of the first pipe table between two line numbers."""
    index = start
    while index < end and not lines[index].lstrip().startswith("|"):
        index += 1
    if index >= end:
        problems.append((start, f"no table under {where}"))
        return []
    header = [cell.lower() for cell in cells(lines[index])]
    if header != columns:
        problems.append((index + 1, f"the columns of {where} are {' | '.join(columns)}; found {' | '.join(header)}"))
        return []
    rows = []
    index += 2  # the header and its rule
    while index < end and lines[index].lstrip().startswith("|"):
        row = cells(lines[index])
        if len(row) != len(columns):
            problems.append((index + 1, f"{len(row)} cells where {where} has {len(columns)} columns"))
        else:
            rows.append((index + 1, dict(zip(columns, row))))
        index += 1
    return rows


def names(cell):
    return [plain_text(part) for part in cell.split(",") if part.strip()]


def read(path):
    """A metamodel's tables as a dict, with its errors and warnings; None when it has no section."""
    lines = path.read_text(encoding="utf-8").split("\n")
    heads = headings(lines)
    anchors = {anchor for _, _, _, anchor in heads}
    errors, warnings = [], []
    section = next((i for i, h in enumerate(heads) if h[1] == 2 and plain_text(h[2]) == SECTION), None)
    if section is None:
        return None
    end = next((h[0] - 1 for h in heads[section + 1:] if h[1] <= 2), len(lines))
    inside = [h for h in heads[section + 1:] if h[0] - 1 < end]
    starts = {plain_text(h[2]): h[0] for h in inside}
    bounds = sorted(h[0] - 1 for h in inside) + [end]

    def table(title, columns):
        if title not in starts:
            errors.append((heads[section][0], f"no heading '### {title}' in the section"))
            return []
        start = starts[title]
        stop = next(bound for bound in bounds if bound >= start)
        return table_after(lines, start, stop, columns, errors, f"the {title.lower()}")

    title = next((plain_text(h[2]) for h in heads if h[1] == 1), path.stem)
    concepts = {}
    for number, row in table("Concept table", CONCEPT_COLUMNS):
        link = re.match(r"^\[([^\]]+)\]\(#([^)]+)\)$", row["concept"])
        if not link:
            errors.append((number, f"a concept is written [Name](#anchor); found {row['concept']!r}"))
            continue
        name, anchor = link.group(1).strip(), link.group(2)
        if name in concepts:
            errors.append((number, f"concept {name} is listed twice"))
            continue
        if anchor not in anchors:
            errors.append((number, f"#{anchor} is not the anchor of a heading of this file (see --headings)"))
        concept = {"anchor": anchor, "line": number}
        keywords = names(row["keyword"])  # several when the language has several kind words for the concept
        if keywords:
            concept["keyword"] = keywords[0] if len(keywords) == 1 else keywords
        if row["specializes"]:
            concept["specializes"] = plain_text(row["specializes"])
        statuses = names(row["statuses"])
        if statuses:
            concept["statuses"] = statuses
        concepts[name] = concept
    for name, concept in concepts.items():
        parent, chain = concept.get("specializes"), [name]
        if parent is not None and parent not in concepts:
            errors.append((concept["line"], f"{name} specializes {parent}, which is not a concept of the table"))
        while parent in concepts:
            if parent in chain:
                errors.append((concept["line"], f"{name} specializes itself through {' > '.join(chain)}"))
                break
            chain.append(parent)
            parent = concepts[parent].get("specializes")

    relations, seen, external = [], set(), []
    for number, row in table("Relation table", RELATION_COLUMNS):
        relation, multiplicity, kind = plain_text(row["relation"]), plain_text(row["multiplicity"]), plain_text(row["kind"])
        if not RELATION_NAME.match(relation):
            errors.append((number, f"a relation's name is lower-case words joined by hyphens; found {relation!r}"))
        if not MULTIPLICITY.match(multiplicity):
            errors.append((number, f"a multiplicity is 1, 0..1, 0..n, 1..n or a..b; found {multiplicity!r}"))
        if kind not in KINDS:
            errors.append((number, f"a kind is one of {', '.join(KINDS)}; found {kind!r}"))
        # In To, a comma separates targets that each take the multiplicity; "or" joins the targets of one
        # relation, which share it: `Goal or Success Metric` with 1 is one goal or one success metric.
        sources = names(row["from"])
        targets = [[part.strip() for part in re.split(r"\s+or\s+", target)] for target in names(row["to"])]
        every_target = [name for target in targets for name in target]
        if not sources or not targets:
            errors.append((number, "a relation has a From and a To"))
        for end_name in sources + every_target:
            if end_name == ANY or end_name in concepts:
                continue
            if ":" in end_name:
                external.append((number, end_name))
            else:
                errors.append((number, f"{end_name} is not a concept of the table"))
        if kind == "containment" and relation != "contains":
            errors.append((number, f"a containment is named contains; found {relation!r}"))
        if kind == "containment" and (ANY in sources + every_target or any(":" in t for t in sources + every_target)):
            errors.append((number, "a containment names concepts of this metamodel on both sides"))
        for source in sources:
            for target in targets:
                for name in target:
                    if (source, relation, name) in seen:
                        errors.append((number, f"{source} {relation} {name} is listed twice"))
                    seen.add((source, relation, name))
                relations.append({
                    "from": source, "relation": relation, "to": target[0] if len(target) == 1 else target,
                    "multiplicity": multiplicity, "kind": kind,
                })

    related = {r["from"] for r in relations}
    for relation in relations:
        related.update([relation["to"]] if isinstance(relation["to"], str) else relation["to"])
    parents = {c.get("specializes") for c in concepts.values()}
    if ANY not in related:
        for name, concept in concepts.items():
            if name not in related and name not in parents and concept.get("specializes") is None:
                warnings.append((concept["line"], f"{name} is in no relation"))
    for concept in concepts.values():
        del concept["line"]
    return {
        "path": path, "layer": layer_of(path), "title": title, "concepts": concepts, "relations": relations,
        "external": external, "errors": errors, "warnings": warnings,
    }


def scalar(value):
    if PLAIN.match(value) and value.lower() not in RESERVED:
        return value
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render(model):
    out = [
        f"# Outline of the {model['title']}: its concepts and relations, without the prose.",
        f"# Generated from {model['path'].name} (section \"{SECTION}\") by outline.py. Do not edit.",
        f"metamodel: {model['layer']}",
        f"title: {scalar(model['title'])}",
        f"source: https://specy.ai/reference/{model['layer']}/metamodel.md",
        "concepts:",
    ]
    for name, concept in model["concepts"].items():
        members = [f"anchor: {scalar(concept['anchor'])}"]
        if "keyword" in concept:
            keyword = concept["keyword"]
            members.append("keyword: " + (scalar(keyword) if isinstance(keyword, str) else "[" + ", ".join(scalar(k) for k in keyword) + "]"))
        if "specializes" in concept:
            members.append(f"specializes: {scalar(concept['specializes'])}")
        if "statuses" in concept:
            members.append("statuses: [" + ", ".join(scalar(s) for s in concept["statuses"]) + "]")
        out.append(f"  {scalar(name)}: {{{', '.join(members)}}}")
    out.append("relations:  # from: [relation, to, multiplicity, kind]; a list as `to` is one target among these")
    by_source = {}
    for relation in model["relations"]:
        by_source.setdefault(relation["from"], []).append(relation)
    for source, rows in by_source.items():
        out.append(f"  {scalar(source)}:")
        for row in rows:
            to = scalar(row["to"]) if isinstance(row["to"], str) else "[" + ", ".join(scalar(t) for t in row["to"]) + "]"
            out.append(f"    - [{row['relation']}, {to}, \"{row['multiplicity']}\", {row['kind']}]")
    return "\n".join(out) + "\n"


def parsed_back(text, model):
    """With PyYAML at hand, the outline read back says what the tables say."""
    try:
        import yaml
    except ImportError:
        return True
    document = yaml.safe_load(text)
    relations = [
        {"from": source, "relation": row[0], "to": row[1], "multiplicity": row[2], "kind": row[3]}
        for source, rows in (document["relations"] or {}).items() for row in rows
    ]
    by_source = {}  # the outline groups the rows by source, in the order the sources first appear
    for relation in model["relations"]:
        by_source.setdefault(relation["from"], []).append(relation)
    expected = [relation for rows in by_source.values() for relation in rows]
    return document["concepts"] == model["concepts"] and relations == expected


def report(model, cross_as_errors, known):
    errors, warnings = list(model["errors"]), list(model["warnings"])
    for number, name in model["external"]:
        layer, concept = name.split(":", 1)
        if layer not in LAYERS.values():
            errors.append((number, f"{layer} is not a metamodel; the layers are {', '.join(LAYERS.values())}"))
        elif layer == model["layer"]:
            errors.append((number, f"{name} is a concept of this metamodel: write {concept}"))
        elif layer not in known:
            (errors if cross_as_errors else warnings).append((number, f"{name}: the {layer} metamodel has no concept table yet"))
        elif concept not in known[layer]:
            (errors if cross_as_errors else warnings).append((number, f"{name}: {concept} is not a concept of the {layer} metamodel"))
    for number, message in sorted(errors):
        print(f"{model['path'].name}:{number}: error: {message}")
    for number, message in sorted(warnings):
        print(f"{model['path'].name}:{number}: warning: {message}")
    return len(errors)


def main(arguments):
    if arguments[:1] == ["--headings"]:
        for number, level, text, anchor in headings(Path(arguments[1]).read_text(encoding="utf-8").split("\n")):
            print(f"{number:5}  {'#' * level:<6} #{anchor}")
        return 0
    check = arguments[:1] == ["--check"]
    chosen = [Path(a).resolve() for a in arguments[1:]] if check else []
    every = sorted(HERE.glob("*-METAMODEL.md"))
    models = {path: read(path) for path in every}
    known = {m["layer"]: m["concepts"] for m in models.values() if m is not None}
    failed = 0
    for path in chosen or every:
        model = models.get(path) or read(path)
        if model is None:
            if chosen:
                print(f"{path.name}: error: no section '## {SECTION}'")
                failed += 1
            continue
        failed += report(model, cross_as_errors=not chosen, known=known)
        if not model["errors"]:
            print(f"{path.name}: {len(model['concepts'])} concepts, {len(model['relations'])} relations")
    if failed or chosen:
        return 1 if failed else 0
    stale = 0
    for path, model in models.items():
        if model is None:
            continue
        text = render(model)
        if not parsed_back(text, model):
            print(f"{path.name}: error: the outline does not read back as the tables")
            return 1
        target = path.with_name(path.name[: -len(".md")] + ".outline.yaml")
        current = target.read_text(encoding="utf-8") if target.exists() else None
        if current == text:
            continue
        if check:
            print(f"{target.name}: error: {'missing' if current is None else 'out of date'}; run outline.py")
            stale += 1
        else:
            target.write_text(text, encoding="utf-8")
            print(f"wrote {target.name}")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
