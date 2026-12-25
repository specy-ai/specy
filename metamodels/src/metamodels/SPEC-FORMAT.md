# Spec format: a specification as a tree of Markdown files

> **Status: draft.** This file defines a format. No reader, writer or check implements it yet; the [soundness rules](#soundness-rules) say what such a check verifies.

A project's specification is a tree of cross-linked Markdown files kept with the code. Part of it is **permanent**: models of the product, its requirements, its domain, its architecture, each an instance of a Specy metamodel and each kept in step with the code. The rest records how the project got there: research, proposals, plans.

This file is the reference for that tree: the kinds of spec, the folder structure, and the concrete syntax of an element.

It sits beside [MODEL-FORMATS.md](MODEL-FORMATS.md), which defines the Markdown encoding of one model in one file (`orders.domain.md`), read by transpiling to the DSL. The spec format is the layer above: many files, several metamodels, and metamodels that have no grammar (the enterprise architecture one today, a UI one later). It asks little of a metamodel: Markdown with one heading per concept, and two tables that list its concepts and its relations ([What the format asks of a metamodel](#what-the-format-asks-of-a-metamodel)). Inside an element, the tables, labelled lines and `specy` islands of MODEL-FORMATS.md still apply.

## Vocabulary

| Term | Meaning |
|---|---|
| **Specification** | The whole tree, by default the `specs/` folder of a repository |
| **Spec** | One unit of it: a model spec (a folder, one metamodel) or a record (one file) |
| **Metamodel** | The Markdown document that defines the concepts a spec instantiates and the relations between them |
| **Element** | An instance of a metamodel concept: a section, a file or a folder, with an identifier |
| **Part** | A section of an element that has no identity of its own (`fields`, `operations`) |
| **Record** | A document that is one element by itself: a research note, an RFC, a plan, an explainer, a principle |
| **Reference** | The identifier of an element, written where another element points to it |

## Kinds of spec

A spec has one of three lifetimes, and the lifetime decides what is checked about it.

| Lifetime | Kinds | Structure | Checked | How it ends |
|---|---|---|---|---|
| **Permanent** | model spec, explainer, principle | A model spec has a metamodel behind every element. An explainer or a principle is one record | A model spec against its metamodel, and against the code and the other artefacts derived from it | It does not: it is edited in place and git keeps its history |
| **Temporary** | RFC, plan | One record, with the sections of its kind | Its references, and that it names what it changed | Frozen once accepted or done; what it decided lives on in the permanent specs |
| **Exploratory** | research | One record | Its references | Kept as evidence when a spec or an RFC cites it, discarded otherwise |

```
research ──evidence-for──► RFC ──changes──► model spec ──governs──► code, schemas, tests
                            ▲                    ▲
                    plan ──implements────────────┘        explainer: teaches all of it
                                                          principle: constrains all of it
```

### Model spec

The elements of one metamodel, written in this format. One spec per metamodel and per subject: a project with two products has two PRD specs.

| Metamodel | `metamodel` value | Containers, outermost first |
|---|---|---|
| Product requirements | `https://specy.ai/reference/prd/metamodel.md` | product › feature |
| System requirements | `https://specy.ai/reference/sysreq/metamodel.md` | requirement set › module |
| Domain | `https://specy.ai/reference/domain/metamodel.md` | organization › context › module |
| Software architecture | `https://specy.ai/reference/architecture/metamodel.md` | architecture › system › container › component; at level 0, organization › system |
| Enterprise architecture | `https://specy.ai/reference/enterprise-architecture/metamodel.md` | enterprise |
| Data & operation | `https://specy.ai/reference/data-operation/metamodel.md` | model › module |

The containers are the `containment` rows of each metamodel's relation table ([What the format asks of a metamodel](#what-the-format-asks-of-a-metamodel)); the column names the main chain.

Rules that agents must follow, each with the check that proves it, are a model spec too: requirements of the system requirement metamodel, or rules and fitness functions of the enterprise architecture one. A permanent spec with no metamodel behind it does not exist in this format.

### Record kinds

A record is one file and one element. Its kind is its type: this section is the metamodel of records, and `instance-of: #rfc` in a record resolves to the heading below. A record needs no `metamodel` line.

| Kind | Lifetime | Holds | Usual statuses |
|---|---|---|---|
| [Research](#research) | exploratory | What was looked at and what it showed | `reading`, `concluded`, `discarded` |
| [RFC](#rfc) | temporary | A design proposal and its decisions | `draft`, `accepted`, `rejected`, `superseded` |
| [Plan](#plan) | temporary | The steps of an implementation | `active`, `done`, `abandoned` |
| [Explainer](#explainer) | permanent | Teaching material for a subsystem or a concept | `living`, `retired` |
| [Principle](#principle) | permanent | Context that belongs to no single system | `active`, `retired` |

The statuses, and the sections named below, are the usual ones and not a closed list: a record may take another word (`stub`) or another outline when its subject asks for it.

#### Research

A record of an investigation: a conversation with an agent and what it decided, a benchmark and the machines it ran on, a reading of existing code or bug reports. Usual sections: summary, corpus and method, findings, confidence and limits. A research note states facts and measurements, and decides nothing.

#### RFC

A design proposal, written to be reviewed and revised: by several models, by people, and again when the implementation meets a problem. Usual sections: the problem, the proposal, the decisions (numbered `D1`, `D2`, … with the reason for each and what would reverse it), open questions. An accepted RFC names the spec elements it creates or changes.

#### Plan

The steps that carry an RFC or a change of a model spec into the code, in order, each with its own status and the check that closes it. A plan with status `done` has no open step.

#### Explainer

Teaching material: how a subsystem works, what a concept means, where to start. Every specification has a **root explainer**, `specs/index.md`: the map that says what each spec and each record decides, so that a reader goes straight to the one that governs a change.

#### Principle

Values, cross-cutting concerns and the lessons of past experiments: what holds for every system and settles a conflict between two specs.

### Relations between records

They are written with `in-relation-to`, as for any element ([Relations](#relations-in-relation-to)).

| Relation | From → to | Meaning |
|---|---|---|
| `derived-from` | any record → RFC | A child document of that RFC; it usually takes a child number ([Identifiers](#identifiers)) |
| `evidence-for` | research → RFC or spec element | What the note supports |
| `changes` | RFC → spec element | What the RFC creates or changes once accepted |
| `implements` | plan → RFC or spec element | What the plan carries into the code |
| `explains` | explainer → spec or record | What the explainer teaches |
| `constrains` | principle → spec or record | What the principle applies to; absent when it applies to everything |
| `supersedes` | record → record of the same kind | The older text no longer holds |

## Structure of a specification

```
specs/
├── index.md                                   root explainer: the map
├── product/                                   model spec, PRD metamodel
├── requirements/                              model spec, system requirement metamodel
├── domain/                                    model spec, domain metamodel
│   ├── index.md                               spec root: Organization Academy
│   ├── elements.md                            spec-wide index: every element of the spec
│   └── training/                              Context Training
│       ├── index.md
│       ├── catalog.md                         Module Catalog, small: one file holds it all
│       └── planning/                          Module Planning, large: a folder
│           ├── index.md                       the module, and the index of the folder
│           ├── entities.md                    6 entities: grouped
│           ├── command-schedule-session.md    14 commands: one file each
│           ├── command-cancel-session.md
│           ├── 0012.000-research-why-trainees-drop-out.md    a record, beside what it studied
│           └── …
├── architecture/                              model spec, software architecture metamodel
└── records/                                   the usual home of a record
    ├── index.md                               every record of the specification, wherever it sits
    ├── 0003-principle-what-we-optimise-for.md
    ├── 0012-rfc-waiting-lists.md
    └── 0012.001-plan-waiting-lists.md
```

1. **A model spec is a folder** whose `index.md` names its metamodel. The folder's name is free.
2. **Inside a model spec, a folder is an element**: a container of the metamodel (the third column of the table above). Its `index.md` opens with that element. Moving a file to another folder therefore changes the model: the element now belongs to another module.
3. **A record is numbered, wherever it sits.** Its usual home is `records/`; it may also sit beside what it is about ([Records](#records)).
4. **Every folder has an `index.md`, and every model spec an `elements.md`** ([Index files](#index-files)).

### Three sizes of an element

The same element is written at one of three sizes, and may grow from one to the next without changing its identifier.

| Size | Written as | Used for |
|---|---|---|
| Section | A heading in a file, with its metadata list | Any element |
| File | `<type>-<name>.md`, opening with the element's heading | An element of a type that is split (below) |
| Folder | `<name>/index.md`, opening with the element's heading | A container whose content no longer fits one file |

`<type>` is the element's type in lower case, its words hyphenated; `<name>` is its identifier: `entity-program.md`, `command-schedule-session.md`, `read-only-entity-product.md`. A folder listed by name is thereby listed by type. The file name is for people and for `ls`: a tool reads the heading.

A container is named by its identifier alone, as a file (`catalog.md`) or as a folder (`catalog/`), so that growing from one to the other keeps its name.

### Two flavors, by count

Within one container, the elements of one type are written in one flavor, chosen by how many they are.

| Elements of the type in the container | Flavor | Where they are |
|---|---|---|
| 5 to 10 | **Grouped** | One file named by the plural of the type (`entities.md`, `value-types.md`, `commands.md`); each element is a top-level section of it |
| more than 10 | **Split** | One file per element (`<type>-<name>.md`), all listed in the container's `index.md` |
| fewer than 5 | Inline | Sections of the container's own file (`catalog.md`, or the folder's `index.md`) |

- One flavor per type and per container, never a mix: a reader who opens `entities.md` has every entity of the module.
- The thresholds are the defaults. A spec that uses others states them in its root (`**thresholds**: 5, 10`). Crossing one is a warning, not an error, so that an eleventh entity does not force a restructuring in the same change.
- Changing flavor changes no identifier and no reference; only the link targets move ([References](#references)).

### Containment

Nesting is the containment relation of the metamodel, and it is never written a second time.

- In a file, an element belongs to the element of the nearest heading above it with a lower level (`## Entity Program` under `# Module Catalog`). The absolute level does not matter, only the nesting.
- A top-level element of a file belongs to the element of its folder's `index.md`.
- The element of an `index.md` belongs to the element of the parent folder's `index.md`.

## Anatomy of a file

A file is a preamble, then one or more elements.

```markdown
**metamodel**: https://specy.ai/reference/domain/metamodel.md

# Module Catalog
- **instance-of**: #module

The programs the academy offers.

## Entity Program
- **instance-of**: #entity
- **in-relation-to**: 0..n [#session](planning/entities.md#entity-session), 1 #manager
- **status**: accepted

A training a client can book.

### fields

| field | type | constraints | description |
|---|---|---|---|
| title | `string` | required | |
| duration | `Duration` | required | |

### operations
…

## Entity Manager
- **instance-of**: #entity

Who answers for the content of a program.
```

`Module Catalog` and its two entities are elements. `fields` and `operations` are parts of `Program`. `#manager` is in this file; `#session` is in another, so it is a link.

### Preamble

The preamble is the labelled lines before the first heading, written `**key**: value`.

| Key | Where | Value |
|---|---|---|
| `metamodel` | Required in a spec's root `index.md`; repeated in every file of the spec | The URL of the metamodel's Markdown. A file that repeats it must give the same value: repeating makes the file readable alone, by an agent that opens nothing else |
| `spec` | A spec's root only | The spec's short name, unique in the specification (`domain`, `requirements`). It qualifies a reference from another spec |
| `status` | Any file | The status of every element of the file that states none |
| `thresholds` | A spec's root only | The two counts of the flavors, when they are not `5, 10` |

A YAML front matter holding the same keys is read as the preamble; a site generator that needs one may keep it.

## Elements

```
element   = heading , metadata , [ description ] , { part | element } ;
heading   = "#"… , type , [ code ] , name ;
metadata  = "- **" key "**: " value , { newline , "- **" key "**: " value } ;
```

### Heading

`<Type> [<code>] <Name>`: the type first, then the code when the identifier scheme gives the type one, then the name.

```markdown
# Entity Program
## Requirement REQ-ENR-004 A full session opens a waiting list
# RFC 0012 Waiting lists for full sessions
```

The type is the concept's keyword, as the metamodel's concept table gives it (`entity`, `read-only entity`, `story`): the kind words of MODEL-FORMATS.md for a metamodel that has a language, the concept's name otherwise. Case is not significant. The heading's type is there for the reader and for `grep`; `instance-of` is what a tool resolves, and the two must name the same concept.

### Metadata

The metadata of an element is the bullet list that comes first under its heading, one `**key**: value` per item, indented or not. Nothing else is metadata.

**A section is an element when its metadata holds `instance-of`.** Any other heading is a part of the element above it: it has no identifier and nothing refers to it.

| Key | Required | Value |
|---|---|---|
| `id` | When the scheme cannot derive it | The element's identifier ([Identifiers](#identifiers)) |
| `instance-of` | Always | `#<anchor>`: the anchor of the heading that defines the concept in the spec's metamodel. `#entity` under the domain metamodel is `https://specy.ai/reference/domain/metamodel.md#entity` |
| `in-relation-to` | No | The relations of the metamodel this element instantiates ([Relations](#relations-in-relation-to)) |
| `status` | No | One word of the type's vocabulary ([Status](#status)) |
| `governs` | No | The derived artefacts the element must agree with ([Alignment](#alignment-with-derived-artefacts)) |
| `check` | No | The command that proves the element holds, in a code span |

Any other key is an attribute the metamodel gives the concept when its value is a single word or number (`**priority**: must`), and an entry of the element's metadata map otherwise. `instance-of` always resolves in the metamodel. Every other reference resolves in the specification.

### Relations: `in-relation-to`

An item of `in-relation-to` instantiates one relation of the metamodel, from this element to another.

```
item         = [ multiplicity ] , [ relation ] , reference ;
multiplicity = "1" | "0..1" | "0..n" | "1..n" | number ".." number ;
```

```markdown
- **in-relation-to**: 0..n #session, 1 #manager
```

A longer list goes under the key, one item per line, each with an optional description after a dash:

```markdown
- **in-relation-to**:
  - 0..n #session — the sessions scheduled for the program
  - 1 #manager — who answers for its content
  - satisfies [requirements#REQ-CAT-002](../../requirements/catalog.md#requirement-req-cat-002-a-program-has-one-manager)
```

- **The relation's name** is the one in the metamodel's relation table: the domain metamodel's `0..n "relates to" relation with other entities` is the row `relates-to`. It may be left out when the table has one row only from the element's type to the target's type; it is required when it has several.
- **The multiplicity** is the cardinality of this relation in the model: one program has zero to many sessions. It is written where the relation's kind is `association`, and nowhere else: a `link` such as `satisfies` has none. The multiplicity of the table's row is something else, a bound on how many items an element may have; it is checked, never written.
- **One side only.** A relation is written on the element the metamodel makes its source. The other direction is derived.
- **Containment is not written.** Being a section of, or a file in, the container is the relation: a row of kind `containment` is never an item.

### References

A reference is an identifier. Where it is written decides how.

| Target | Written | Example |
|---|---|---|
| An element of the same file | `#<id>` | `#session` |
| An element of another file of the spec | A link whose text is `#<id>` | `[#session](planning/entities.md#entity-session)` |
| An element of another spec | A link whose text is `<spec>#<id>` | `[requirements#REQ-ENR-004](../requirements/enrolment.md#…)` |
| A record | A link whose text is `#<number>` | `[#0012.000](0012.000-research-why-trainees-drop-out.md)` |
| A metamodel concept, in `instance-of` only | `#<anchor>` | `#entity` |
| A derived artefact, in `governs` only | A path from the repository root, in a code span | `` `src/catalog/program.ts` `` |

The link text is the reference; the URL is where it stands today. When an element moves to another file, as it does when its type changes flavor, the text stays and a tool rewrites the URL. A link whose text resolves and whose URL does not lead to that element is an error a tool repairs. A text that resolves to nothing is an error it cannot repair.

References in prose follow the same forms. Only those in metadata instantiate relations.

### Body

After the metadata come the description (the first paragraph), the parts, and the elements it contains.

- A part is a heading that names what it lists (`fields`, `operations`, `states`). Under a metamodel that has a language, its content is written as MODEL-FORMATS.md says: a table for field-like rows, a `specy` island for an operation body, a state machine or an invariant.
- A relation to another element is written once, in `in-relation-to`, and not again as a labelled line of the body (`**Satisfies:**`, `**References:**`).
- A part becomes an element when something must refer to it: an operation a requirement traces to gets its own heading, `instance-of` and identifier.
- Any other Markdown is allowed and means nothing to a tool: a diagram, a rationale, an example.

## Identifiers

Every element has one identifier, unique in its spec. `<spec>#<id>` is unique in the specification.

An identifier is made of letters, digits, `-`, `.` and `_`, and compared without regard to case. It is a name, not a path: it does not change when the element moves to another file, another flavor or another folder.

A spec states its scheme in a section of its root `index.md`:

```markdown
## Identifiers

| type | scheme | pattern | example |
|---|---|---|---|
| (default) | name | the element's name in kebab-case | `program`, `schedule-session` |
| requirement | code | `REQ-<module shortname>-<3 digits>` | `REQ-ENR-004` |
```

| Scheme | The identifier is | Where it is written | Suits |
|---|---|---|---|
| `name` | The element's name in kebab-case: `Program` gives `program`, `ScheduleSession` gives `schedule-session` | Nowhere: it is derived from the heading | Domain, architecture, data & operation, enterprise architecture |
| `code` | A prefix and a counter, as the pattern says. A code is never reused and never renumbered | In the heading, after the type | Requirements, features, user stories, decisions |
| `number` | `<number>` for a record, `<parent number>.<3 digits>` for a record `derived-from` another, to any depth (`0012`, `0012.000`, `0012.000.001`) | In the heading and in the file name | Records |

- **An explicit `id` wins.** `- **id**: program` pins the identifier whatever the heading says, so that renaming the element breaks no reference.
- **Two elements with the same name** in one spec both take an explicit `id`, qualified by their container: `catalog.program` and `archive.program`.
- **A local identifier** names an element inside another: `<id of the outer>/<local>`, as in `program/publish` for an operation of Program, or `REQ-ENR-004/waiting-order` for one property of a requirement.
- The anchor a Markdown renderer gives a heading (`#entity-program`) is not the identifier. It appears in link URLs only.

## Status

`status` is optional. Without one, nothing is claimed about the element.

The status of an element is its own, else that of its file's preamble, else that of the nearest `index.md` above it. It is one word, optionally followed by the date it was set: `accepted, 2026-12-22`.

A metamodel that gives a concept its statuses, in the *Statuses* column of its concept table, decides its vocabulary: a PRD feature is `proposed`, `accepted`, `in-progress`, `delivered`, `deferred` or `rejected`. A record takes the statuses of its kind ([Record kinds](#record-kinds)). Every other element takes these:

| Status | Meaning | What the alignment check does |
|---|---|---|
| `draft` | Being written; nothing is built from it | Nothing |
| `accepted` | Agreed; the artefacts are expected to follow | Reports what is not built yet, as work to do |
| `implemented` | The artefacts exist and are meant to agree | Reports any disagreement as an error |
| `verified` | The artefacts were compared with the element and agree | Reports any disagreement as an error, and sets the status back to `implemented` |
| `deprecated` | Still in the artefacts, to be removed | Reports any new use as an error |

`verified` is set either way: by a person after a review, or by the tool that ran the element's `check` and saw it pass. The date says when: `verified, 2026-12-25`.

## Alignment with derived artefacts

A permanent spec is kept in step with what is derived from it: code, schemas, migrations, tests, generated documents. Two metadata keys carry the link.

```markdown
## Entity Session
- **instance-of**: #entity
- **status**: implemented
- **governs**: `src/planning/session.ts`, `db/migrations/0007_session.sql`
- **check**: `npm test -- planning/session`
```

- `governs` lists files or folders, from the repository root. An element with no `governs` takes that of its container. A record may govern paths too: a principle that rules a folder, an RFC that rules the files it introduced.
- `check` is the command that fails when the artefacts and the element disagree.
- A path under `governs` that does not exist is an error for an `implemented` element. A file of the repository that no element governs is reported once, so that the specification says what it leaves out.

How an artefact is compared with an element depends on the metamodel and belongs to its tools: extracting a model from the code and comparing the two (`specy:domain-extract-from-code`, `specy:sysreq-extract-from-code`) is one way, running `check` is another.

## Index files

There are two indexes. Every folder has an `index.md`: its table of contents. Every model spec has, at its root, an `elements.md`: every element of the spec in one table, so that an agent finds where an identifier lives by reading one file.

### The index of a folder

```markdown
**metamodel**: https://specy.ai/reference/domain/metamodel.md

# Module Planning
- **instance-of**: #module

Sessions, their trainers and their rooms.

## Index

| id | type | name | file | status |
|---|---|---|---|---|
| session | entity | Session | [entities.md](entities.md#entity-session) | implemented |
| room | entity | Room | [entities.md](entities.md#entity-room) | accepted |
| schedule-session | command | ScheduleSession | [command-schedule-session.md](command-schedule-session.md) | implemented |
| cancel-session | command | CancelSession | [command-cancel-session.md](command-cancel-session.md) | draft |
| 0012.000 | research | Why trainees drop out | [0012.000-research-why-trainees-drop-out.md](0012.000-research-why-trainees-drop-out.md) | concluded |
```

- The `## Index` section has one row per element of the folder, one per record that sits in it, and one per sub-folder pointing to its `index.md`.
- A spec's root `index.md` also holds the `spec` name and the `## Identifiers` section.
- `records/index.md` lists every record of the specification, wherever it sits.
- The root explainer, `specs/index.md`, lists the specs, with one line on what each decides.

### The index of a spec

```markdown
**metamodel**: https://specy.ai/reference/domain/metamodel.md
**spec**: domain

# Elements of domain

| id | type | name | file | status |
|---|---|---|---|---|
| cancel-session | command | CancelSession | [training/planning/command-cancel-session.md](training/planning/command-cancel-session.md) | draft |
| catalog | module | Catalog | [training/catalog.md](training/catalog.md#module-catalog) | |
| program | entity | Program | [training/catalog.md](training/catalog.md#entity-program) | accepted |
| session | entity | Session | [training/planning/entities.md](training/planning/entities.md#entity-session) | implemented |
```

- One row per element of the spec, whatever its size and wherever it is, sorted by identifier. Records are not in it: they are in `records/index.md`.
- One element per line, so that a search for `| session |` answers without reading the table.

Both indexes are derived: the files are the truth and a tool rewrites the tables. A row with no element, or an element with no row, is an error.

## Records

A record is one file, named `<number>-<kind>-<name>.md`: the number, then the kind, then a few words of the title (`0012-rfc-waiting-lists.md`). Its first heading is the record, and the metadata of that heading is its header.

Its usual home is `records/`. It may sit anywhere else in the specification when that is where a reader would look for it: a research note in the folder of the module it studied, a plan beside the spec it implements. In a folder of a model spec a record is not an element of the model; its file name opens with a number and its `instance-of` names a record kind, which is how the two are told apart.

Little is required of a record: a number no other record has, a heading, and an `instance-of`. The rest of this section is convention, and a check reports a departure from it as a warning at most.

```markdown
# RFC 0012 Waiting lists for full sessions
- **instance-of**: #rfc
- **status**: accepted, 2026-12-01
- **in-relation-to**:
  - changes [domain#session](../domain/training/planning/entities.md#entity-session)
  - changes [requirements#REQ-ENR-004](../requirements/enrolment.md#requirement-req-enr-004-a-full-session-opens-a-waiting-list)
- **governs**: `src/planning/waiting-list/`

## Problem
…
## Decisions

- **D1. A waiting list is ordered by enrolment time.** *Reason:* … *Reversed by:* …
```

- The number is the identifier, unique in the specification wherever the record sits. A new record takes the next free number. A record `derived-from` another usually takes a child number under it, so the research and the plan of RFC 0012 are `0012.000` and `0012.001`. Numbers are kept for ever: a citation in code or in another record must keep resolving.
- The file name, the heading and `instance-of` name the same kind. When they disagree, `instance-of` decides.
- The sections under the heading are free; the [record kinds](#record-kinds) say which are usual.
- A decision, a step or a finding that other files cite is written with a local identifier (`0012/D1`), as a bold label at the start of its paragraph or list item.

What usually happens to a record when its lifetime ends:

| Kind | When | Then |
|---|---|---|
| RFC | `accepted` | Its `changes` items exist in the permanent specs. From then on the specs are the truth, and the RFC is the reason; it is revised only to record that the implementation changed a decision |
| RFC | `rejected`, `superseded` | Kept, for the reason. A superseding RFC says so with `supersedes` |
| Plan | `done`, `abandoned` | Kept while a record cites it; deleted otherwise |
| Research | `concluded` | Kept while an `evidence-for` item points from it to something that still exists |
| Research | `discarded` | Deleted, or kept with one line saying why it led nowhere |

## What the format asks of a metamodel

A metamodel is a Markdown document, `<NAME>-METAMODEL.md`. The format reads three things from it.

1. **One heading per concept.** `instance-of: #entity` is the anchor of that heading, so a metamodel adds headings and never renames one.
2. **A section `## Concepts and relations`**, the metamodel in two tables. They restate what the prose defines and add nothing: where they differ, the prose is right.
3. **Its outline**, `<NAME>-METAMODEL.outline.yaml`, beside it: the two tables as YAML. It is what a check, or an agent, reads in place of the prose: 1 to 9 KB where the prose is 30 to 120.

### The concept table

| Column | Holds |
|---|---|
| Concept | The concept's name, linked to the heading that defines it: the anchor of `instance-of` |
| Keyword | The type an element's heading opens with; several, separated by commas, when the language has several (`api interface`, `spi interface`). A concept with no keyword is abstract: an element is an instance of a concept that specializes it |
| Specializes | The concept it is a kind of. A relation to or from that concept holds for it too |
| Statuses | The words `status` takes on an element of the concept, when the metamodel defines them |

### The relation table

One row reads: one *From* has *Multiplicity* *To* through *Relation*.

| Column | Holds |
|---|---|
| From | The concept whose element states the relation |
| Relation | The name an `in-relation-to` item uses: lower-case words joined by hyphens |
| To | The target concept. A comma separates targets that each take the multiplicity. `A or B` is one relation whose target is one of these, the multiplicity counting them together. `(any)` is every concept of the metamodel, and `layer:Concept` a concept of another one (`sysreq:Requirement`) |
| Multiplicity | How many *To* one *From* has: `1`, `0..1`, `0..n`, `1..n`. It bounds the number of items (S6) |
| Kind | `containment`: stated by nesting, never by an item (S7); the relation is then named `contains`. `association`: an item that carries the cardinality the model gives the relation. `link`: an item with no cardinality |

### The outline

```yaml
metamodel: prd
source: https://specy.ai/reference/prd/metamodel.md
concepts:
  Feature: {anchor: feature, keyword: feature, statuses: [proposed, accepted, in-progress, delivered, deferred, rejected]}
  User Story: {anchor: user-story, keyword: story}
relations:  # from: [relation, to, multiplicity, kind]; a list as `to` is one target among these
  Feature:
    - [contains, User Story, "1..n", containment]
    - [advances, Goal, "0..n", link]
  Hypothesis:
    - [predicts-movement-on, [Goal, Success Metric], "1", link]
```

The outline is generated and never edited. `outline.py`, beside the metamodels, checks the two tables of every metamodel (anchors that exist, concepts that are listed, names of other metamodels that resolve) and writes the outlines; `outline.py --check` fails when a table is wrong or an outline is out of date.

## Soundness rules

A specification is sound when all of these hold. They are what a check of the format verifies, and none needs more than the files and the outlines of the metamodels.

| Rule | Statement |
|---|---|
| S1 | Every file of a model spec has one `metamodel`, its own or the root's, and the two agree |
| S2 | Every element has an `instance-of` that resolves to a concept of its metamodel that has a keyword, and the type in its heading is that keyword |
| S3 | Every element has exactly one identifier, formed as the spec's scheme says, and no two elements of a spec share one |
| S4 | Every reference resolves to an element, and the URL of its link leads to that element |
| S5 | Every `in-relation-to` item instantiates a row of the metamodel's relation table from the element's concept, or one it specializes, to the target's; it is named when several rows fit; a multiplicity is written on an `association` only |
| S6 | The number of items of a relation on an element is within the multiplicity of its row |
| S7 | An element is nested only in an element whose concept has a `containment` row to its own |
| S8 | Within a container, the elements of a type are in one flavor |
| S9 | Every `index.md` lists exactly the elements and the records of its folder, every `elements.md` exactly the elements of its spec, and `records/index.md` exactly the records of the specification |
| S10 | Every `status` of an element of a model spec is a word of the vocabulary of its type |
| S11 | Every record has a number that no other record of the specification has, and an `instance-of` that names a record kind |

Warnings, not errors:

- a type past a threshold in the wrong flavor;
- an `implemented` or `verified` element with neither `governs` nor `check`, its own or inherited;
- a record whose file name, heading and `instance-of` do not name the same kind, or whose child number has no parent;
- an accepted RFC with no `changes` item, a done plan with an open step, a research note that nothing cites.

## Relation to the other formats

- **The Markdown encoding of MODEL-FORMATS.md** (`orders.domain.md`) is one model in one file with a front matter `specy: domain`. A model spec holds the same model, cut by container and by type, with identifiers and relations made explicit. Converting between the two is a matter of moving each `in-relation-to` item to the labelled line the language gives that relation, and back.
- **The DSL** (`.domain`, `.prd`, `.sysreq`, `.arch`) remains where a language's semantics live. A model spec of a metamodel that has a language is valid when the model it converts to is.
- **The `.spec` file** of the reference (a business requirement confronted with a domain model, with its projected changes) is a temporary spec in this vocabulary: it proposes a change to a permanent one, as an RFC does.
