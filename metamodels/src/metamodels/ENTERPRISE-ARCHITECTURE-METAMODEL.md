# Enterprise Architecture metamodel

> **Status: draft.** This file proposes the concepts and relations of an enterprise-scope layer for Specy. There is no grammar, no file extension and no skill for this layer yet; the concrete syntax in the [worked example](#worked-example) is illustrative only. The bounded-context concepts it references do have a grammar: subdomains, bounded contexts and aggregates in `.domain`; products and releases in `.prd`; systems, dependencies, flows, phases, containers and interfaces in `.arch`; structs and the lineage between them in `.dataop`. The points still to settle are listed under [Open questions](#open-questions).

![Specy Enterprise Architecture metamodel](../../EA-metamodel.svg)

This file defines an **enterprise architecture** metamodel: the concepts needed to describe an organization's architecture as a whole — why it invests, who owns what, which rules hold everywhere, and how the landscape moves from its current state to a target one.

The other Specy metamodels each describe one thing in depth: a product (`.prd`), its requirements (`.sysreq`), a domain (`.domain`), a system (`.arch`), its data and operations (`.dataop`). They all work at **bounded-context scope** — one model, one language, one team. The level 0 of `.arch` is the one exception: it maps an organization's landscape — its systems, what each one masters, how they depend on each other — but says nothing of why they exist or who answers for them. None of them answers the questions that only appear when there are many of them: which capability does this context serve, which team owns it, is it allowed to call that other system synchronously, what replaces it next year.

This metamodel adds that **enterprise scope**, and it does so by wrapping the existing models instead of re-describing them. It defines eight packages:

| Package | Scope | Answers | Concepts | Described by |
|---|---|---|---|---|
| [Strategy](#strategy-package) | enterprise | why, and how it is measured | Goal, Capability, Value Stream, Metric | this metamodel |
| [Organization](#organization-package) | enterprise | who | Team, Ownership, Interaction | this metamodel |
| [Product](#product-package) | product | what is delivered, and to whom | Product, Release | `.prd` |
| [Domain](#domain-package) | bounded context | what the business knows | Subdomain, Bounded Context, Aggregate | `.domain` |
| [System](#system-package) | bounded context | what runs | System, Container, API | `.arch`: level 0 for systems, dependencies and flows; levels 2–3 for containers and interfaces |
| [Data](#data-package) | bounded context | what is stored and where it flows | Schema, Lineage | `.dataop` structs and their `derives from` clauses; `.arch` types |
| [Governance](#governance-package) | enterprise, cross-cutting | what must hold, and how to comply | Principle, Rule, Fitness Function, Architecture Characteristic, Pattern, Decision, Waiver, Technology, Practice | this metamodel |
| [Transformation](#transformation-package) | enterprise, cross-cutting | what changes, and when | Plateau, Gap, Initiative, Milestone, Enabler | this metamodel; an enabler comes from a product's backlog |

Strategy, Organization, Product, Domain, System and Data form a chain: strategy and organization give a bounded context its reason and its owner, a product ties goals to the systems that realize it, and the domain is realized by systems and data. Governance and Transformation are **cross-cutting**: a rule may constrain an element of any package, and a plateau may contain elements of every package. Two concepts stay outside the packages: the [Enterprise](#enterprise) root and the [View](#view). With them, the eight packages hold thirty-three concepts.

It borrows from ArchiMate (goal, principle, capability, value stream, plateau, gap), from Team Topologies (team types, interaction modes), from evolutionary architecture (fitness functions), from architecture decision records, from the Thoughtworks Technology Radar (its four rings), and from Tanusree McCabe's *Fundamentals of Enterprise Architecture* (patterns and technology standards, the anatomy of a decision, metrics). It also takes from the [practices of the Continuous Architecture community](https://github.com/continuous-architecture/toolkit/tree/main/content/french/practices) (product, release, enabler, architecture characteristic, interaction), from Svyatoslav Kotusev's *The Practice of Enterprise Architecture* (the origin and status of an initiative, the disposition of a system, the horizon of a plateau) and from Gregor Hohpe's *The Software Architect Elevator* (the assumptions of a decision, interface standards, the view). It is deliberately smaller than any of them (see [Mapping to ArchiMate](#mapping-to-archimate)).

## What this metamodel is NOT

- It is **not a second description** of the domain, the systems or the data. The three bounded-context packages name concepts that live in `.domain`, `.arch` and `.dataop` files — subdomains, the level-0 landscape and lineage included — and add only what is visible from above: the capability an element serves, who owns and funds it, how sensitive its data is, which rules constrain it and which plateaus it exists in. An enterprise model that restates an aggregate's fields, or lists a system the level-0 landscape does not have, is wrong by construction.
- It is **not ArchiMate**. There is no business-process layer (a value stream is an ordered list of capabilities, not a process), no actor/role/collaboration vocabulary and no generic relationship algebra (serving, triggering, flow, access…). Each relation here is named and has one meaning.
- It is **not a portfolio or project-management tool**. An initiative carries what explains an architecture change — the gaps it closes, the goals it serves, its milestones — not budgets, staffing or task breakdowns. Of a product's backlog, only the [enablers](#enabler) are referenced, and only when they touch an element of the model.
- It is **not an org chart**. Teams appear as owners of things; reporting lines, headcount and people are out of scope.
- It is **not a CMDB, nor a deployment model**. Environments, nodes and provisioned resources are out of scope: they stay in the `.arch` deployment view and in the teams' tools. Of deployment, this metamodel keeps only a system's [choice of runtime](#choice-of-runtime).

## Convention

Every concept in this metamodel carries a **name**, a **description** and a **metadata** map (arbitrary key/value pairs). These attributes are implicit and not repeated in each definition below.

The metadata map is for what has no attribute yet. An attribute that a rule reads must be declared on its concept, with a stated purpose, the lifecycle of its value and the quality rules it obeys: attributes are what governance runs on, and a rule over a free key checks a value nobody has agreed to keep current.

**Scopes.** A concept has one of three scopes. At *enterprise scope*, it exists once for the whole enterprise and spans bounded contexts. At *product scope*, it belongs to one product and is described by what the product's team already keeps: a `.prd`, a backlog. At *bounded-context scope*, it belongs to one bounded context and is described by a Specy model. The package table above gives the scope of each package.

**Element references.** Governance and Transformation concepts, and Ownership, point at "an element": any named concept of any package, including the concepts of the Specy models behind the bounded-context packages (a module, a component, a connector, a struct, a level-0 dependency or flow). Wherever a relation below says *element*, it means such a reference. An element is referenced, never copied.

**Element kinds.** A [practice](#practice) and a [view](#view) point at *kinds* of element ("decisions", "systems"), not at named elements. An element kind is one of the concepts of this metamodel.

**Decided positions.** The ring of a technology or a practice, the disposition of a system and the investment priority of a capability are positions: a dated value that says what the enterprise has chosen to do with an element. A position changes only by a decision, and that decision gives it its date.

**Implicit correspondence by naming.** As in the Data & Operation metamodel, an enterprise-scope reference to a bounded-context-scope concept is resolved by name: the enterprise is the `organization` of the `.domain` files and of the level-0 `.arch` file, a subdomain or a bounded context named here is the `.domain` one of the same name, a system is the level-0 `system` of the same name, a product is the `.prd` one of the same name, a plateau is the level-0 `phase` of the same name when there is one, and a technology is the one a `technology` string names. An explicit reference is needed only when names diverge.

**Stable identifiers.** The governance and transformation concepts that other artifacts cite carry unique, stable identifiers, following the rule already used for features and requirements — the identifier never changes when the element is renamed, and is never reused:

- **Principle**: `PRIN-NNN`
- **Rule**: `RULE-NNN`
- **Pattern**: `PAT-NNN`
- **Practice**: `PRAC-NNN`
- **Decision**: `ADR-NNN`
- **Waiver**: `WVR-NNN`
- **Initiative**: `INIT-NNN`

## Enterprise

The root of the model: the organization whose architecture is described. It is the same thing as the `organization` of the domain metamodel and the level-0 `organization` of the architecture metamodel, under the same name, seen with everything that surrounds its bounded contexts and its systems. Each correspondence holds once its file exists: a landscape is often mapped before any domain model, and a capability map before either.

Relations:
- 0..1 "corresponds to" relation with a domain organization (`.domain`)
- 0..1 "corresponds to" relation with an architecture organization (the level-0 `.arch` file)
- 1..n "pursues" relation with goals
- 1..n "has" relation with capabilities (the capability map)
- 0..n "has" relation with value streams
- 0..n "tracks" relation with metrics
- 1..n "is staffed by" relation with teams
- 0..n "offers" relation with products
- 0..n "defines" relation with architecture characteristics
- 0..n "adopts" relation with principles
- 0..n "publishes" relation with patterns
- 0..n "catalogues" relation with technologies
- 0..n "adopts" relation with practices (whatever their ring)
- 0..n "records" relation with decisions
- 1..n "is described by" relation with plateaus (at least the baseline)
- 0..n "publishes" relation with views

---

## Strategy package

Strategy states what the enterprise is trying to achieve, what it must be able to do to get there, and how it will know it has. It is the reason every other element exists: an element that no capability and no goal can be traced to is a candidate for retirement.

### Goal

An outcome the enterprise pursues, stated so that its achievement can be judged.

A goal has:
- **statement**: the outcome, measurable (e.g. "Decide 80% of consumer loan applications in under ten minutes").
- **horizon**: the date or period by which it should be met.

A goal is measured by one or more [metrics](#metric), each with a **baseline value** (the value the metric had when the goal was set, with the date it was taken) and the **target value** to reach by the horizon. Read as an OKR, the goal is the objective and each metric with its baseline and its target is a key result. A target alone says where to arrive, not how far there is to go: without the baseline, the value a milestone contributes cannot be read as progress. A goal refined into sub-goals may be judged through them; any other goal has at least one measure.

A goal is owned like any strategy element: its owner is the team that answers for reaching it. The initiatives that serve it have owners of their own.

An enterprise goal is not a product goal. The `goal` of the PRD metamodel belongs to one product; an enterprise goal spans products, and product goals **contribute to** it. The two keep the same word — the enterprise one is ArchiMate's goal — and are told apart by scope: an enterprise goal is declared in the enterprise model, a product goal in a `.prd`.

Relations:
- 0..n "refined into" relation with sub-goals
- 0..n "measured by" relation with metrics, each with a baseline value and a target value (a key result)
- 0..n "requires" relation with capabilities (the capabilities whose creation or improvement the goal depends on)
- 0..n "contributed to by" relation with products, through their product goals (`.prd`)
- 0..n "served by" relation with initiatives
- 0..1 "owned by" relation with a team (through an ownership)

### Capability

Something the enterprise is able to do, named independently of how it is done, by whom and with which system ("Underwrite a loan", "Collect a payment"). Capabilities are stable: teams reorganize and systems are replaced far more often than a capability appears or disappears. That stability is what makes the capability map the anchor for everything below it.

A capability has a **kind**:

| Kind | Meaning | Realized by |
|---|---|---|
| `business` | something the business does, for its customers or for itself ("Underwrite a loan") | subdomains: the parts of the problem space it falls in |
| `technical` | something the platform does for the systems ("Deliver a notification", "Scale a service automatically", "Monitor a service") | systems, directly — typically systems owned by a `platform` team |

A technical capability is not an area of the business, so it does not pass through a subdomain. Recording it as a `generic` subdomain would hide what a platform team provides behind the vocabulary of the problem space.

Capabilities decompose into a tree, usually two or three levels deep, and a capability decomposes into capabilities of its own kind. Only leaf capabilities are realized.

A capability may carry an **investment priority**: does the enterprise want to strengthen it in the coming period? It is a [decided position](#convention), reviewed every year like a ring of the radar. A goal that "requires" a capability already makes it a priority. The attribute serves the remaining case: a capability the enterprise wants to strengthen whatever the strategy of the moment.

Relations:
- 0..n "decomposes into" relation with sub-capabilities (of the same kind)
- 1..n "realized by" relation with subdomains (leaf `business` capabilities)
- 0..n "realized by" relation with systems (leaf `technical` capabilities; at least one in the target plateau)
- 0..n "stage of" relation with value streams
- 0..n "required by" relation with goals
- 0..n "improved by" relation with initiatives
- 0..n "filled by" relation with technologies (`technical` capabilities)
- 0..1 "owned by" relation with a team (through an ownership)

### Value Stream

An optional, ordered sequence of **stages** through which the enterprise delivers an outcome, from what starts it to what it delivers ("Lend to a consumer": verify identity, underwrite, disburse). Each stage is a business capability. A value stream names capabilities, never systems, teams or activities: it is not a process model — no actors, no branches, no tasks — and stays at the level of ArchiMate's value stream.

It earns its place by explaining **why** two bounded contexts integrate. When the subdomains of two contexts realize successive stages of one value stream, something has to pass from one to the other; when they share no value stream, a dependency between them needs another reason. The value stream says that two contexts must integrate; the context map and the level-0 dependencies say how.

A value stream has:
- **trigger**: what starts it (a request, an event).
- **outcome**: what it delivers at its end.

Relations:
- 1..n "has stage" relation with business capabilities, in order (a capability may be a stage of several value streams)
- 0..n "measured by" relation with metrics (its end-to-end lead time, the share of that time spent waiting)
- 0..1 "owned by" relation with a team (through an ownership)

### Metric

An indicator the enterprise measures, defined once so that a goal, a milestone and a fitness function that speak of the same number use the same definition. A metric is not a target: the target belongs to the element that uses the metric.

A metric has:
- **indicator**: what is measured, precisely enough to be computed ("share of consumer applications decided in under 10 minutes, per calendar month").
- **unit**: `%`, minutes, a count, an amount.
- **data source**: where the values come from — a system, a schema, a report, a survey.
- **frequency**: how often a value is taken.
- **kind**: `leading` (moves before the outcome, early enough to act on) or `lagging` (records the outcome once it has happened).
- **nature**: `direct` (it measures the outcome that is wanted) or `proxy` (it measures what is easy to count and comes close). A goal followed only through proxies can be met on paper without being met in fact.

Relations:
- 0..n "measures" relation with goals, each with a baseline value and a target value (a key result)
- 0..n "measures" relation with value streams
- 0..n "contributed to by" relation with milestones, each with the value expected at the milestone's date, then the value observed
- 0..n "evaluated by" relation with fitness functions, each with a reference value, a target and a failure threshold
- 1..1 "owned by" relation with a team (through an ownership)

---

## Organization package

Organization records who is accountable for what. It exists because of Conway's law: the structure of the systems follows the structure of the teams, so a model that knows one and not the other cannot explain the architecture it describes.

### Team

A long-lived group of people that owns elements. A team has a **type**, taken from Team Topologies:

| Type | Purpose |
|---|---|
| `stream-aligned` | delivers a flow of business change for one or a few bounded contexts |
| `platform` | provides internal services that other teams consume |
| `enabling` | helps other teams acquire a capability, then steps back |
| `complicated-subsystem` | owns a part that needs rare specialist knowledge |

A team also has a **mission**, in one sentence, and **commitments** to the other teams: what it provides, how fast, and how to reach it.

Two teams that work together declare it with an [interaction](#interaction).

Relations:
- 0..n "holds" relation with ownerships
- 0..n "follows" relation with practices
- 0..1 "part of" relation with a parent team
- 0..n "takes part in" relation with interactions
- 0..n "delivers" relation with products, as owner or as contributor (derived from its ownerships)

### Ownership

A first-class link between **one team**, **one element** and **one role**. It is a concept of its own, not an attribute of the element, for three reasons: it changes on its own schedule, it belongs to a plateau like any other element (the owner in the target state may differ from today's), and its absence or duplication is something a rule can detect.

| Role | Meaning |
|---|---|
| `owner` | accountable for the element: decides its evolution, answers for its defects |
| `sponsor` | funds the element: pays for building and running it |
| `steward` | accountable for the meaning and quality of data (schemas) |
| `operator` | runs the element in production |
| `contributor` | delivers a part of the element, under the authority of its owner: one of the teams that deliver the same product |

Governance and strategy elements are owned like any other. The owner of a rule triages its findings, the owner of a fitness function keeps it running and its verdicts trustworthy, the owner of a pattern, a practice or a technology keeps it current, the owner of a goal answers for reaching it, the owner of a metric answers for its values, the owner of a view keeps it useful to its audience; a decision is usually owned by the team that decided it.

Constraints:
- An element has at most one `owner`. Two owners is a finding; so is none, for the kinds of element a rule declares must be owned.
- A bounded context shall have exactly one owner, and a team should own few of them: a context split between teams loses its single language, and a team spread over many contexts exceeds its cognitive load.
- A product has exactly one owner, even when several teams deliver it; the others are `contributor`. Two owners would leave its priorities with no one to settle them.
- Every rule and every fitness function shall have exactly one owner, the team that triages its findings. A `must` rule nobody owns blocks changes with no one to appeal to; a `should` rule nobody owns produces reports nobody reads.
- Every practice, and every technology on the `adopt` ring, shall have exactly one owner: the team that keeps the entry current, answers the teams that rely on it, and proposes when it changes ring. A default choice nobody owns is one nobody upgrades.

Relations:
- 1..1 "held by" relation with a team
- 1..1 "of" relation with an element (goal, capability, value stream, metric, subdomain, bounded context, system, container, API, schema, principle, rule, fitness function, pattern, decision, technology, practice, initiative, product, architecture characteristic, view)

### Interaction

A first-class link between **two teams** and **one mode**, with a **subject**: what they work on together (the API one of them provides, the system they are taking over as a pair). The modes are those of Team Topologies:

| Mode | Meaning |
|---|---|
| `collaboration` | the two teams work together on one subject, for a limited time |
| `x-as-a-service` | one provides, the other consumes, with as little exchange as possible |
| `facilitating` | one helps the other acquire a capability |

An interaction is a concept for the same reasons as an ownership. It changes on its own schedule; it belongs to a plateau, since today's interactions often differ from those of the target organization; and its absence is something a rule can detect, for instance between two teams whose systems depend on each other.

The mode should agree with the context-map pattern between the bounded contexts the two teams own, which the level-0 dependencies between their systems repeat: a Partnership or Shared Kernel implies `collaboration`; an Open Host Service or Customer/Supplier relation implies `x-as-a-service`.

Relations:
- 2..2 "joins" relation with teams
- 0..n "about" relation with elements

---

## Product package

The product is the scale at which most architecture practices work: a team chooses its technologies there, protects qualities there and plans its releases there. The package is described by `.prd` files (see PRODUCT-REQ-METAMODEL.md). The enterprise view references a product and its releases by name, and adds the owner, the systems that realize the product, the enterprise goals it contributes to and the milestones a release delivers. It restates neither features nor user stories.

### Product

The `product` of the PRD metamodel: what a team designs, delivers and keeps alive for its users, a good or a service. Its **vision** — who it exists for, and which problem it solves — is read from the `.prd`.

A product is not a system. The product is what the user receives; the system is what runs to provide it. A product may be realized by several systems, and a system may serve several products. The systems that "realize" a product are those built and evolved for it. A platform it consumes is not one of them: that shows as a dependency between systems.

A product is **delivered by** one or more teams. One of them is its `owner`: it answers for the product, its vision and its priorities. The others are `contributor`. When several teams deliver a product, the owner is one of them or their parent team.

**Consistency with the systems.** The teams of a product and the owners of its systems have to match, both ways. Every system that realizes the product is owned by a team that delivers it, or by a team that is part of one of them. Every `contributor` team owns at least one system that realizes the product. A system owned by a team foreign to the product signals one of two cases. Either that team is missing from the contributors, or the system is a service the product consumes: it is then declared through a dependency and an `x-as-a-service` [interaction](#interaction), and leaves "realized by".

The **technology frame** of a product is its selection from the enterprise's radar: the technologies and practices it retains. An entry retained outside the `adopt` ring has to be explained: a decision establishes it, an enabler or an initiative trials it, or a waiver covers it.

Relations:
- 0..1 "corresponds to" relation with a PRD product (`.prd`)
- 0..n "realized by" relation with systems
- 0..n "contributes to" relation with goals, through its product goals (`.prd`)
- 0..n "prioritizes" relation with architecture characteristics (those the team has chosen to protect)
- 0..n "retains" relation with technologies and practices (its technology frame)
- 0..n "has" relation with releases
- 0..n "has" relation with enablers
- 0..n "specifies" relation with initiatives
- 1..1 "owned by" relation with a team (through an ownership)
- 0..n "contributed to by" relation with teams (through ownerships with the role `contributor`)
- 1..n "delivered by" relation with teams (derived: its owner and its contributors)

### Release

The `release` of the PRD metamodel: a dated increment of a product. At enterprise scope, a release may be marked **MVP**, the first increment put in users' hands.

A release is the product-side counterpart of a [milestone](#milestone). It answers two questions: which enablers are planned for when, and which state of the architecture the release assumes. That state needs no concept of its own: it is the `declared` members of the plateau reached by the milestone the release delivers.

Relations:
- 1..1 "belongs to" relation with a product
- 0..1 "follows" relation with a previous release
- 0..n "contains" relation with enablers
- 0..n "delivers" relation with milestones

---

## Domain package

The domain package is described by `.domain` files (see DOMAIN-METAMODEL.md), subdomains included. The enterprise view adds the links that tie the problem-space partition and the bounded contexts to strategy, to a team and to the systems that realize them.

### Subdomain

An area of the problem space: a part of the business the enterprise has to deal with, whether or not software exists for it. A subdomain is classified by its strategic value:

| Classification | Meaning | Typical consequence |
|---|---|---|
| `core` | where the enterprise differentiates | built in-house, by the strongest team, modeled in depth |
| `supporting` | necessary, specific to the business, not differentiating | built simply, or outsourced |
| `generic` | a problem every business has | bought or adopted, not built |

A subdomain is problem space; a bounded context is solution space. The ideal is one bounded context per subdomain. Several contexts for one subdomain usually records history (a legacy system next to its replacement); one context covering several subdomains is a context that has grown too large. A subdomain may also have no context at all — a part of the business run on spreadsheets, by hand, or in a product nobody has modeled — which is why it is modeled by zero or more contexts. Only the target plateau requires a context, and only for a `core` or `supporting` subdomain: a `generic` one may stay served by a bought product, reached through an SPI interface.

*Declared in `.domain`, at organization scope (`subdomain Underwriting core`); each bounded context names the subdomains it `models`. The `.domain` file never refers to capabilities: a capability states the subdomains that realize it, here.*

Relations:
- 1..n "realizes" relation with business capabilities (stated on the capability, with `realized-by`)
- 0..n "modeled by" relation with bounded contexts (at least one in the target plateau, unless `generic`)
- 0..1 "owned by" relation with a team (through an ownership)

### Bounded Context

The bounded context of the domain metamodel: the boundary within which one model and one language hold. It is the pivot of this metamodel — the place where enterprise scope meets the Specy models. Everything above explains why it exists and who owns it; everything below is how it is built, stored and run.

Relations visible at enterprise scope (the context's modules and its context map stay in the `.domain` file and are not repeated here):
- 1..n "models" relation with subdomains (`models`, in the `.domain` file)
- 1..1 "owned by" relation with a team (through an ownership)
- 1..n "realized by" relation with systems (each system's level-0 `realizes context`, in the `.arch`; inside a detailed system, components realize the context's modules)
- 0..n "contains" relation with aggregates (through its modules)

### Aggregate

The aggregate of the domain metamodel: a cluster of entities with one root that enforces their integrity. At enterprise scope it matters for one reason: it is the **system of record** for its data. Every schema should trace back, directly or through lineage, to the one aggregate that masters it, and through it to the one system that masters the aggregate at level 0 (see [System](#system)).

Relations added at enterprise scope:
- 0..n "mastered as" relation with schemas

---

## System package

The system package is a view over level 0 of the architecture metamodel (see SOFTWARE-ARCHITECTURE-METAMODEL.md, Level 0 — Organization): the systems of the organization's `.arch` file, the dependencies between them and the flows that detail those dependencies. Containers and interfaces come from the systems that are detailed, inline or in their own `.arch` file. The set of all level-0 systems is the enterprise's application portfolio. This layer adds who owns and funds each system, the technical capabilities it realizes and the plateaus it exists in; it never keeps a second list of systems.

### System

The level-0 `system` of the architecture metamodel: one software system, named for its role, with its purpose, its product when it is bought, the bounded contexts it `realizes` and the concepts it `masters` and `handles`. At enterprise scope it is the unit of the application portfolio — what is funded, owned, replaced and retired. A black-box system, one nobody details, is a full member of the portfolio; it simply has no containers.

A system realizes bounded contexts, technical capabilities, or both. One that realizes neither cannot be traced to any capability, and is a candidate for retirement.

A system has a **disposition**: what the enterprise has decided to do with it.

| Disposition | Meaning | New dependencies on this system |
|---|---|---|
| `invest` | it will be extended | encouraged |
| `reuse` | it is sound and will be kept up | allowed |
| `maintain` | it stays in service, without evolving | discouraged |
| `retire` | it will be switched off | forbidden |

The disposition is a [decided position](#convention). It completes the plateaus without repeating them: the plateau says when a system disappears, the disposition says how to behave towards it until then. Without it, the model cannot say "this system stays, but nobody should connect to it any more".

A system may state its **cadence**: the rate at which it is expected to change, as a delivery period (every week, every six months). A `critical` dependency aligns the faster system on the slower one: a weekly system that waits for a half-yearly one ships at the pace of the second.

**System of record, at two grains.** Level 0 states it per system: a system `masters` the main entities and aggregates it is the source of truth for. The [aggregate](#aggregate) states it per schema: an aggregate is "mastered as" the schemas that persist it. The two agree: a schema mastered by an aggregate of a context the system realizes persists a concept that system masters, whether or not its `masters` list names it — that list holds the main concepts, not an inventory. When several systems realize the context, the aggregate's system of record is the one whose `masters` names it; a second system mastering it is the two-masters defect that level 0 already reports.

**Platform** is derived, not declared: a platform is a system owned by a `platform` team whose `enterprise`-visible APIs are `self-service` and consumed by two or more other systems. A system of a `platform` team that can only be obtained on request is a technical layer, not a platform.

**Legacy** is derived as well: a system one of whose technologies is `hold` or past its end of support, and which still realizes a bounded context or a capability of the target plateau.

Relations (the first four are stated in the `.arch`):
- 0..n "realizes" relation with bounded contexts (`realizes context`)
- 0..n "contains" relation with containers (none for a black box)
- 0..n "depends on" relation with systems and external systems (level-0 dependencies, each with its criticality when stated)
- 0..1 "uses" relation with a technology (a bought system's product, by name)
- 0..n "runs on" relation with technologies of kind `runtime` (by name; read from the containers of a detailed system)
- 0..n "realizes" relation with technical capabilities
- 0..n "realizes" relation with products
- 1..1 "owned by" relation with a team (through an ownership)
- 0..1 "funded by" relation with a team (through an ownership with the role `sponsor`)

#### Choice of runtime

A system's description says what it runs on: its **runtime**, the language or execution platform chosen for it (Java 21, a Kubernetes distribution, a serverless offering). The runtime is named as a [technology](#technology) of kind `runtime` and resolves by name to the catalogue.

This is all the metamodel keeps of deployment. Choosing a runtime is an architecture choice: it commits operations, the team's skills and the cost of a later change. The environments, nodes and resources that implement it stay in the `.arch` deployment view.

For a detailed system, the runtime is read from the technologies of its containers and is not repeated. For a black box, it is stated here, on the system. Changing runtime goes through a decision.

### Container

The `container` of the architecture metamodel, in a system detailed at level 2: a separately runnable or deployable unit with a free-form technology. Its technology resolves by name to the [technology](#technology) catalogue.

Relations added at enterprise scope:
- 0..n "provides" relation with APIs
- 0..1 "uses" relation with a technology (by name)

### API

The published surface of a system: the interfaces its containers and components **provide** to other systems, and the channels on which it publishes messages. Inside one `.arch` file these are `interface` and `channel`; the enterprise view gathers those that cross a system boundary, because they are what other teams depend on. A black-box system's API is an interface it provides as a whole.

An API has a **visibility**: `internal` (same bounded context), `enterprise` (other contexts), or `public` (partners, customers).

It also has an **access mode**: `self-service` (through a portal or a call, with no human in the way) or `on-request` (through a ticket or a conversation). That is what separates a platform from a mere technical layer.

Who consumes an API is not declared on it. Level 0 already says which system depends on which, and each flow along a dependency says what it carries and over what; inside a detailed system, the connectors that realize those flows name the interface or channel they use. An API's consumers are the downstream systems of the dependencies whose flows or connectors use it. Each of those dependencies may state a **criticality** — `critical` (the downstream system is down when the upstream one is), `degraded` (it keeps running with reduced service) or `tolerant` (no user-visible impact) — and the consumption has the criticality of its dependency. A dependency without one is unstated, which is not the same as `tolerant`.

Level 0 already computes a system's **blast radius** from it: the systems that go down with it are those that depend on it, directly or transitively, through `critical` dependencies. The enterprise view reads the same walk through ownership, to name the teams whose systems go down, and extends it along the `degraded` dependencies to the systems that lose service. Unstated dependencies on the way make the answer incomplete, and are listed with it.

Relations:
- 1..1 "provided by" relation with a container, or with its system when the system is a black box
- 0..n "exposes" relation with schemas
- 0..n "follows" relation with technologies of kind `interface` (the protocol or format it conforms to)
- 0..n "consumed by" relation with systems (derived from level-0 dependencies and their flows; each consumption has its dependency's criticality)

---

## Data package

The data package is described by `.dataop` files (structs and the lineage between them — see DATA-OPERATION-METAMODEL.md) and by the type system of `.arch` files (structs and channel message types). This layer adds what is decided enterprise-wide: classification, retention and stewardship.

### Schema

A named data shape, at rest (a `.dataop` struct, persisted) or in motion (an `.arch` struct or message type, exchanged).

A schema has, at enterprise scope:
- **classification**, in two independent parts:
  - a **sensitivity level**: how much harm disclosure would do. The levels are an enterprise setting, ordered from least to most sensitive. The default ladder is `public`, `internal`, `confidential`, `restricted`; an enterprise bound to another ladder, a government's for instance, declares that one instead.
  - a **personal** marker: whether the schema holds data about identifiable people. It does not depend on the level: a schema of customer addresses is `personal` and `confidential`, a staff directory `personal` and `internal`.
- **retention**: how long instances may be kept, when a rule or a regulation says so.

The two parts of the classification answer different rules. Who may read a schema and how it is protected follow its level; how long it may be kept and whom it may be passed to follow, among other things, its marker. A single scale would force a choice between them: a `personal` schema could not also say how confidential it is.

Relations:
- 0..1 "masters" relation from an aggregate (the system of record; absent for a derived schema)
- 0..n "derived from" relation with schemas (through lineage)
- 0..n "exposed by" relation with APIs
- 0..n "follows" relation with technologies of kind `interface` (an event format, for instance)
- 0..1 "stewarded by" relation with a team (through an ownership)

### Lineage

A directed **derives from** link between two schemas, possibly in different bounded contexts, optionally naming what carries the data: a level-0 flow, an API or a channel. Lineage is how the model knows that a reporting table, a search index or a read-only entity in another context is a copy of something mastered elsewhere.

The domain metamodel's read-only entity (master data) is one case of lineage, declared from the consumer's side; lineage states the same fact enterprise-wide and across more than one hop.

Level 0 states the same kind of fact one grain up. A flow that `carries Account as Customer` says that the ERP's customers are made from the CRM's accounts; a lineage says which schema derives from which, and may name that flow as its carrier. The flow is the precedent, the lineage the detail: a lineage between schemas of two different systems that no flow between those systems explains is reported.

Lineage enables three checks: impact (which schemas are affected when a source changes), classification (a derived schema is at least as sensitive as the most sensitive of its sources, and `personal` as soon as one of them is, unless a decision says otherwise), and provenance (a schema with no aggregate and no lineage has no system of record).

*Authored in `.dataop`, as a `derives from` clause in the body of the derived struct: `derives from { catalog.Product via "flow 12" }`. A source in another model is declared as an `external struct` and named by its qualified name; `via` names the carrier, a level-0 flow cited by its number (a string) or an interface or a channel of the architecture model (a name); under `observed`, `?` marks a candidate source. The link is between structs: field-by-field mapping is out of scope.*

Relations:
- 1..1 "from" relation with a source schema
- 1..1 "to" relation with a derived schema
- 0..1 "carried by" relation with a level-0 flow or an API

---

## Governance package

Governance states what must hold across the enterprise, gives teams the means to comply, and keeps track of where it does not hold. It is cross-cutting: its concepts point at elements of every package.

The nine concepts form one loop with two halves. On the **enforcement** side, a principle says what the enterprise wants, rules make it checkable, and fitness functions check them; an architecture characteristic names the quality a fitness function protects. On the **enablement** side, patterns show the approved structure for an element to satisfy a rule, practices the way of working for a team to satisfy it, and technologies the components, libraries and interface standards systems are built with; technologies and practices together make up the technology radar. A waiver records an accepted violation, and a decision is where principles, rules, patterns, practices, radar rings and waivers come from. A principle without a rule cannot be checked; a rule without a principle has no stated reason; a `must` rule with no fitness function is not checked, and one with no proven pattern, no practice on the `adopt` ring and no system that applies it by default is a mandate that leaves each team to invent its own way to comply.

**The technology radar** is a [view](#view): every technology and every practice, grouped by category and placed on a ring, each with its success criteria. Its purpose is that teams build with the same technologies and work in the same ways, that every entry is actually used and has a visible effect, and that the whole keeps up with the state of the art. Technologies and practices share its vocabulary: a **category** (data stores, messaging, delivery, observability…), free text for a practice and read from the technical capabilities it fills for a technology; **success criteria**, the measurable outcome expected of the entry, which every entry states — it makes explicit why the entry is there, instead of leaving it to the hype; and a **ring**:

| Ring | Meaning |
|---|---|
| `adopt` | the default choice, in production use |
| `trial` | under evaluation in at least one initiative |
| `assess` | worth exploring; no production use |
| `hold` | no new use is started; names its successor when one exists |

A ring changes only by a decision. A radar whose rings never move goes stale — it records what was true when it was written — and trials keep it moving: a `trial` entry moves to `adopt` or to `hold` once its initiatives have measured it against its success criteria. A rule may read the ring like any declared attribute: "every container's technology is `adopt`, or `trial` under an initiative, or its use is waived".

**The debt register** is a view as well, computed and never kept by hand: every known departure from what governance asks or the target plans, each with its owner and its way out. It gathers the waivers in force, with their importance, their expiry and the initiative that remediates them; the gaps a decision established; the uses of a `hold` technology or practice; and the elements that apply a `deprecated` pattern. Each entry is an element the model already holds, so the register can neither list a debt the model does not know nor forget one it does.

**Review.** Principles, rules, patterns, practices and technologies carry a **last-reviewed** date: the last time their owner confirmed that the element still holds — the principle still wanted, the rule's risk still real, the pattern still the best way, the ring still right. The enterprise sets the period after which an element that has not been reviewed is stale, as it does for the members of the baseline. A ring that stays where it is after a review is confirmed; a ring nobody has reviewed is stale, wherever it sits.

**Scope.** Principles, rules and patterns carry a **scope**: `team`, `org-unit` or `enterprise`, with the same meaning as for a [decision](#decision). A standard does not have to hold for the whole enterprise: a team may set itself a rule for its own elements only. A rule of scope `team` or `org-unit` names the team concerned, and applies only to the elements owned by that team or by the teams that are part of it.

### Principle

A durable statement of how the enterprise intends to build and run its architecture. Principles are few and change rarely.

A principle has:
- **statement**: the principle itself, in one sentence.
- **rationale**: why the enterprise holds it.
- **implications**: what it costs and what it rules out.

Relations:
- 1..n "refined into" relation with rules
- 0..n "served by" relation with practices
- 0..n "applied by" relation with decisions
- 0..1 "established by" relation with a decision
- 0..1 "owned by" relation with a team (through an ownership)

### Rule

A constraint that can be checked against elements. Where a principle says "bounded contexts are loosely coupled", a rule says "no synchronous connector joins components of two different bounded contexts".

A rule has:
- **statement**: the constraint.
- **applies to**: the kind of element it constrains, with an optional filter (connectors whose ends are in different bounded contexts; schemas marked `personal`).
- **severity**: `must` (a violation blocks) or `should` (a violation is reported).
- **risk**: what the rule mitigates — the outage, cost, exposure or lock-in that follows when it is broken. It is the rule's reason, stated where a team meets it: a rule whose risk nobody perceives is the first one worked around.
- **remediation window**: how long a violation may stand, from the date its verdict first found it, before it is fixed or covered by a waiver. The enterprise sets a default window per severity, shorter for `must` than for `should`, and a rule may override the default of its own severity.
- **waivable**: yes by default. No waiver can lift a rule that is not waivable, which is the case of a rule that applies a legal obligation.
- **source**: optionally, the external text the rule exists to comply with (a regulation, a standard, a contract) and the clause it applies (`"GDPR art. 5"`, `"PCI DSS 4.0 req. 3.5"`). The source is a citation, not a concept: this metamodel describes no regulation, but it can list the rules a regulation gives rise to, and so what has to be reviewed when the regulation changes.

Severity stays two-valued. Proportionality — a consequence commensurate with the risk — comes from the risk and the window, not from more levels.

Several constraints already written as "shall" in the other metamodels are natural rules: the domain metamodel says interactions between bounded contexts should be asynchronous; a rule lets an enterprise make that a `must`, or waive it for one integration.

A rule is not a non-functional requirement. An NFR is an [architecture characteristic](#architecture-characteristic) with an expected level and a perimeter. An organization-scoped NFR (see SYSTEM-REQ-METAMODEL.md) states a quality the running platform shall have, and is decomposed into context-level requirements. A rule constrains the shape of the architecture itself. A rule may exist because of an NFR, and then names it. An obligation that a regulation places on the running platform is first an NFR, and the rule that follows derives from it; an obligation on the shape of the architecture (which systems may call which, which data may leave a context) is cited by the rule directly, as its source.

A rule is enabled by a pattern or a practice, and also by a system or a technical capability. A single delivery pipeline that refuses a non-compliant container enforces the rule better than a document does.

The **enforcement mode** of a rule is derived:

| Mode | Read from the model |
|---|---|
| by decree | only `manual` and `detective` fitness functions verify the rule |
| by infrastructure | the rule is enabled by a system |
| at run time | a fitness function whose target is `runtime` verifies it |
| by anticipation | a `proven` pattern enables it before the first finding falls |

Relations:
- 1..n "refines" relation with principles
- 0..n "verified by" relation with fitness functions
- 0..n "enabled by" relation with patterns, practices, systems and technical capabilities
- 0..n "waived by" relation with waivers
- 0..n "derives from" relation with organization-scoped requirements (`.sysreq`)
- 0..1 "established by" relation with a decision
- 1..1 "owned by" relation with a team (through an ownership)

### Fitness Function

A repeatable, objective check. A fitness function verifies a rule, protects an [architecture characteristic](#architecture-characteristic), or does both. It has:
- **target**: what it inspects — `model` (the Specy files), `code`, or `runtime`.
- **mode**: `automated` or `manual` (a review, an audit).
- **kind**: `preventive` (stops a violation from getting in: a check that blocks a merge or a deployment) or `detective` (finds a violation already there: a scheduled scan, a runtime probe, an audit).
- **enforcement point**: where in the delivery path it runs — `plan`, `design`, `build`, `test`, `deploy` or `run`.
- **trigger**: when it runs — on change, on a schedule, continuously.
- **verdict**: per element, `pass`, `fail`, `waived` or `not-assessed`, with the revision of the models (or, for a `runtime` check, the date) at which it was last evaluated, and, while the violation stands, the date it was **first found**. That date is what the rule's remediation window counts from: it does not move when the check runs again and finds the same violation.

`not-assessed` is the verdict on an element the function could not evaluate: a `code` or `runtime` check of an element that exists only in a target plateau, or an element a manual review has not reached yet. It never counts as a pass.

A fitness function does not need an enterprise rule to exist first. A team may choose three characteristics to protect for its product and write three functions. The function then says which elements it is **about**; when it verifies a rule, that perimeter comes from the rule. A function that protects one characteristic is called atomic; one that protects several, holistic.

A fitness function may also evaluate a [metric](#metric) — a deployment frequency, a share of asynchronous integrations — instead of answering a yes-or-no query. It then gives three values: the **reference value** (measured at the start), the **target** (the level to reach and hold) and the **failure threshold** (the level not to cross). The verdict keeps the measured value, so that following it shows a trend.

A function with no rule that stays at `fail` is restored by an [enabler](#enabler). No waiver can cover it, since a waiver exempts from a rule.

Model-level fitness functions are where the Specy models pay off: because `.domain`, `.arch` and `.dataop` files are machine-readable, many rules are queries over them and need neither the code nor a running system. "Every required port is wired", "no sync connector crosses a bounded context", "every `personal` schema has a steward" are all of that kind. They run at `design`, before any code exists, and are preventive by nature.

The earlier and the more preventive the check, the cheaper the violation. The shares of preventive and of automated fitness functions measure the governance itself, and are metrics like any other.

A `must` rule with no fitness function is a finding: nothing checks it. So is an element of the baseline whose verdict on a `must` rule stays `not-assessed`: the rule is checked, but not there.

Relations:
- 0..n "verifies" relation with rules
- 0..n "protects" relation with architecture characteristics (it verifies at least one rule or protects at least one characteristic)
- 0..n "about" relation with elements (mandatory when it verifies no rule)
- 0..1 "evaluates" relation with a metric, with a reference value, a target and a failure threshold
- 0..n "restored by" relation with enablers
- 1..1 "owned by" relation with a team (through an ownership)

### Architecture Characteristic

A quality a system must keep while it evolves: response time, behaviour under load, operability, security, ease of change. It is reference data of the enterprise, like a technology: each characteristic is defined once, so that two teams that speak of "resilience" speak of the same thing.

A non-functional requirement is a characteristic with an expected level and a perimeter. A fitness function carries both: its target and its failure threshold give the level, the elements it is about give the perimeter. When the quality is also stated as an NFR in a `.sysreq`, the fitness function checks that requirement; the characteristic is what the two have in common.

Relations:
- 0..n "prioritized by" relation with products
- 0..n "protected by" relation with fitness functions
- 0..1 "owned by" relation with a team (through an ownership)

### Pattern

A reusable way to comply: the approved *how* that goes with a rule's *what*. Where RULE-007 forbids synchronous connectors between bounded contexts, a pattern shows how two contexts integrate asynchronously — events published on a channel through an outbox, a read-only entity on the consumer's side — and points at the template that sets it up.

A pattern has:
- **problem**: the situation it addresses, in the words a team would use to look for it.
- **solution**: the approach, its structure and its trade-offs.
- **applicability**: when to use it, and when to do without.
- **form**: `design` (a described approach), `implementation` (a library or module to use as is), `reference-implementation` (a working example to copy) or `template` (a generator or starter that produces the solution).
- **status**: `candidate` (proposed, not yet applied), `proven` (applied by at least one element) or `deprecated` (not to be applied any more; existing applications are migrated).

A pattern is enablement, not enforcement, and is not itself a rule. Only when there is truly one acceptable way to solve a problem does a rule require the pattern, and it then says so in its statement.

Relations:
- 1..n "enables" relation with rules
- 0..n "applied by" relation with elements (the systems, containers, connectors or schemas built with it; at least one for a `proven` pattern)
- 1..1 "owned by" relation with a team (through an ownership)
- 0..1 "established by" relation with a decision

### Decision

An architecture decision record. It has:
- **trigger**: what made the decision necessary, `feature`, `technical-constraint`, `production-issue` or `architecture-intent`.
- **context**: the forces at play.
- **assumptions**: what must stay true for the decision to hold. The context describes the situation when the choice is made; the assumptions say what the choice depends on afterwards.
- **alternatives**: the options considered, each with the factors for and against it — its trade-offs. The option chosen is one of them, and it states at least one drawback: a decision that matters always has a cost. A record with no alternative is an assertion, not a decision.
- **decision**: the option chosen, and why it wins over the others.
- **consequences**: what follows, good and bad.
- **status**: `proposed`, `deferred`, `escalated`, `accepted`, `rejected` or `superseded`.
- **date**.
- **decide by**: optionally, the date after which waiting costs more than deciding (the last responsible moment).
- **scope**: `team`, `org-unit` or `enterprise` — how far its effects reach.
- **reversibility**: `one-way` (costly or impossible to undo: a data store, a vendor contract, a public API) or `two-way` (cheap to reverse if it proves wrong).

One team is accountable for a decision and **decides** it. Other teams are **consulted** before it is taken, or **informed** once it is.

**Scope and escalation.** Scope can be derived from the owners of the elements the decision affects: it is `team` when one team owns them all, `org-unit` when their owners share an ancestor team (through "part of"), and `enterprise` when they share none. The deciding team must be the single owner, for a `team` decision, or a common ancestor of all the owners otherwise; an `enterprise` decision is taken by a team with no parent, an architecture board or its equivalent. A decision decided below that level exceeds its decider's reach and escalates. Escalation leaves a trace: the decision takes the status `escalated` and names the team it goes up to. A declared scope narrower than the derived one is reported.

**Reversibility** sets how much a decision must show: a `one-way` decision lists at least two alternatives and consults at least one team besides the decider. Whatever its reversibility, a decision that establishes a gap or a target plateau lists the status quo, keeping the baseline as it is, among its alternatives: a change is justified against not changing, not only against other changes.

A decision does not stay `proposed` beyond the period the enterprise sets, or beyond its "decide by" date when it has one. A proposal nobody decides still gets decided, by default, by whoever acts first.

Postponing a decision is another matter. The more uncertain the future, the more waiting is worth. The status `deferred` says that the postponement is deliberate; it requires a "decide by" date.

**Assumptions** give a decision its expiry. When an assumption falls, the decision comes back for review, with the waivers it grants. A `one-way` decision always states its assumptions.

**Accepted technical debt** that breaks a rule or departs from the target is recorded as an element, never only as free text in the consequences: debt that violates a rule is a [waiver](#waiver) the decision grants, and debt that departs from the target is a [gap](#gap) the decision establishes. Either way it has an expiry or an initiative, a check can find it, and the debt register lists it. A risk accepted as a trade-off that breaks no rule and leaves the target as it is belongs in the consequences, like any other consequence. When the same risk is accepted decision after decision, a rule is missing.

Decisions are how governance and transformation change: a principle, a rule, a pattern, a practice or a technology's ring is established, amended or retired by a decision, and so are the disposition of a system and the investment priority of a capability; every waiver is granted by one, and a target plateau or a gap may be established by one — a target architecture is the sum of the decisions that shape it. Principles and rules that predate the decision log simply have no establishing decision.

Relations:
- 0..n "establishes" relation with principles, rules, patterns, technologies, practices, plateaus and gaps, and with system dispositions and capability investment priorities
- 0..n "applies" relation with principles
- 0..n "grants" relation with waivers
- 0..n "affects" relation with elements
- 0..n "triggered by" relation with elements, when the model knows what made it necessary (the verdict of a fitness function, an enabler)
- 0..n "informed by" relation with enablers of kind `spike`
- 0..1 "escalated to" relation with a team
- 0..1 "supersedes" relation with a decision
- 1..1 "decided by" relation with a team
- 0..n "consulted" relation with teams
- 0..n "informed" relation with teams
- 0..1 "owned by" relation with a team (through an ownership; usually the deciding team)

### Waiver

An approved, time-boxed exception: named elements are allowed to violate one rule until a date. It has:
- **justification**: why the violation is accepted.
- **expiry**: the date after which the violation counts again. Mandatory — a waiver without an expiry is a rule change, and belongs in a decision.
- **remediation**: how the violation will be removed.
- **importance**: `minor`, `moderate` or `major`. A `major` waiver is decided higher up, at `org-unit` or `enterprise` scope.
- **compensating controls**: optionally, what reduces the rule's risk while the violation stands: a manual review, an extra alert, a timeout with a fallback. A waiver of a `must` rule should state them. The rule exists because of a risk, and the waiver leaves that risk open.

A waiver is in force only while the decision that grants it is `accepted`. When that decision is superseded, its waivers lapse with it, unless the superseding decision grants them again; a waiver granted by a decision that is still `proposed`, or was `rejected`, was never in force. No waiver lifts a rule that is not waivable.

Relations:
- 1..1 "exempts from" relation with a rule
- 1..n "applies to" relation with elements
- 1..1 "granted by" relation with a decision
- 0..1 "introduced by" relation with an initiative (the one that created the violation, when there is one)
- 0..1 "remediated by" relation with an initiative
- 0..n "remediated by" relation with enablers

### Technology

An entry of the enterprise's technology catalogue: a concrete software element available to build systems with — a product, a framework, a managed service, a language or runtime — with an interface and documentation, or a standard those systems conform to, and the enterprise's position on it. It is reference data — the enterprise's technology standards, and half of its [technology radar](#governance-package) — and it gives the free-form technology strings of the other models something to be checked against.

A technology has:
- **name**: the product, written as the models write it (`"PostgreSQL"`, `"Kafka"`). A container's `technology`, and a bought system's, resolves to the technology of the same name when one exists; a string that resolves to nothing is unknown to the catalogue, which a rule may report. The name is the technology's identity: it carries no stable identifier.
- **kind**: `component` (a stateful software element that runs somewhere and exposes an interface — an API, a UI, a CLI — and a service level: an identity provider, a database), `library` (a software element built into its user's own code, with a programmatic interface: a circuit-breaker library), `runtime` (a language or execution platform that containers are built with and run on: Java 21, Node.js 22, a Kubernetes distribution). Approved languages are the oldest technology standard, and a container's `technology` string names one as often as a product. The fourth kind is `interface` (a protocol, a format or a specification that elements conform to, with nothing running: HTTP, an event format, an API description). An interface standard says how the pieces fit together and leaves teams free to choose the rest.
- **category**: its group on the radar — data stores, messaging, delivery, observability… It is read from the technical capabilities the technology fills; a technology that fills none, a language for instance, keeps a free-text category.
- **ring**: the enterprise's position on it — `adopt`, `trial`, `assess` or `hold`.
- **success criteria**: the measurable outcome expected of it ("events reach their consumers in under a second at p99").
- **end of support**: optionally, the date on which the vendor or the community stops maintaining the technology. It is a fact, which nobody has to approve; the ring is a decision.

A code snippet or a template is not a technology: it is a [pattern](#pattern)'s `form`, `reference-implementation` or `template`. A library that a pattern of form `implementation` ships is catalogued as well, as a technology of kind `library`.

The rings take over the champion/challenger vocabulary of technology standards: `adopt` is the champion, `trial` a challenger under evaluation, and `hold` covers both the deprecated technology and the one never approved. A `hold` technology names its successor when one exists: what its users migrate to. The end of support separates two cases that `hold` mixes: the technology its vendor is abandoning, and the one the enterprise has chosen to leave.

Relations:
- 0..1 "succeeded by" relation with a technology (what to migrate to, for a `hold` one)
- 0..n "fills" relation with technical capabilities (the function it provides; one product may fill several)
- 0..n "followed by" relation with APIs and schemas (for a technology of kind `interface`)
- 0..n "retained by" relation with products
- 0..n "trialled by" relation with initiatives and enablers (at least one trial for a `trial` one)
- 0..1 "established by" relation with a decision (the one that set its current ring)
- 0..n "used by" relation with containers and bought systems (by name)
- 0..n "runs" relation with systems (for a technology of kind `runtime`)
- 0..n "used by" relation with practices
- 0..1 "owned by" relation with a team (through an ownership; exactly one for an `adopt` one)

### Practice

A way of working that teams follow: what people do, with why they do it — the principles it serves — and how, which its description tells, naming the technologies it relies on when there are any. *Progressive rollout* is one: a release reaches a growing share of users, is watched at each step, and is rolled back automatically when a step fails. *Log level per request* is another: the log level is raised for one request, and carried with it from service to service, instead of for a whole service.

A practice is not a [pattern](#pattern). A pattern is a solution structure that elements apply — the systems, containers, connectors and schemas built with it; a practice is a way of working that teams follow, and no element of the models applies it. Both are enablement, and both enable rules: an outbox makes a connector comply with RULE-007 whatever the team's habits, and progressive rollout makes releases comply with a rule on how they reach users whatever the system's structure.

A practice has:
- **statement**: what people do, in one sentence.
- **category**: its group on the radar — delivery, observability…
- **ring**: `adopt`, `trial`, `assess` or `hold`, with the same meaning as for a technology.
- **success criteria**: the measurable outcome expected of it ("a faulty release reaches under 5% of users before it is rolled back").
- **favourable context** and **unfavourable context**: when the practice works, and when it fails.

A `hold` practice names its successor when one exists: the way of working its teams move to.

A practice says what it **produces**: the kinds of element that following it leaves in the model. The practice of decision records produces decisions; that of fitness functions produces fitness functions. "This team follows the practice" then becomes checkable: a team that owns nothing of what the practice produces does not follow it.

Relations:
- 0..n "serves" relation with principles (its why)
- 0..n "enables" relation with rules
- 0..n "uses" relation with technologies (by name)
- 0..n "produces" relation with element kinds
- 0..n "practised by" relation with teams (each of which "follows" it)
- 0..n "retained by" relation with products
- 0..n "trialled by" relation with initiatives and enablers (at least one trial for a `trial` one)
- 0..1 "succeeded by" relation with a practice (what to move to, for a `hold` one)
- 0..1 "established by" relation with a decision (the one that set its current ring)
- 1..1 "owned by" relation with a team (through an ownership)

---

## Transformation package

Transformation describes change over time. It is cross-cutting: a plateau contains elements of every package, including teams, ownerships, interactions and rules.

### Plateau

A state of the architecture that holds for a period. A plateau has a **kind**: `baseline` (what exists now), `target` (where the enterprise wants to be) or `transition` (a stable intermediate state).

A plateau is a selection, not a copy: it names the elements that exist in that state. An element in the baseline and absent from the target is to be retired; the reverse is to be built.

A `target` or `transition` plateau has a **horizon**, the date or period it aims at, and a **perimeter**: the whole enterprise, or a part of it (an org unit, a top-level capability).

The further the horizon, the less detail the plateau goes into. One plans wide and far with little detail, or narrow and near with much, never both. A plateau that aims beyond the period the enterprise sets (one year by default) lists only coarse-grained elements: capabilities, subdomains, bounded contexts, systems, teams. Containers, APIs and schemas do not appear in it. For the same reason, only the first plateau after the baseline has to have an initiative for every gap and every retirement.

The two ends of a transformation match the two ways Specy models are produced. The baseline is largely **extracted** from what runs today (the `*-extract-from-code` skills, the `observed` conformance level of `.dataop`); the target is **designed**. The two select their elements accordingly. The baseline is the content of the models at a named **revision** of the repository that holds them — the state the last extraction ran against. A target or transition plateau is a declared selection: it lists its members **explicitly**.

Each member carries a **provenance** — `declared` (written by a person or a design agent) or `extracted` (recovered from code or from a running system) — and a **verified-on** date, the last time it was checked against what runs. In the baseline both are read from the models at its revision: what an `*-extract-from-code` skill produced, or an `observed` `.dataop` model holds, is `extracted` and verified on the date of its extraction; everything else is `declared`. Drift then becomes a finding. A baseline element not re-verified within the period the enterprise sets is stale, and an extracted element that contradicts a declared one — a dependency the code reveals and the landscape lacks — is reported, never silently reconciled.

A plateau may correspond by name to a phase of the level-0 roadmap (see SOFTWARE-ARCHITECTURE-METAMODEL.md, Phase). The two answer different questions: a phase changes **how** a flow is carried, a plateau says **what** exists. A flow that exists only from the second phase on is a member of the plateau of that name, and not of the baseline.

Constraints:
- An enterprise has exactly one baseline plateau.

Relations:
- 0..n "contains" relation with elements, each with a provenance and a verified-on date
- 0..1 "follows" relation with a previous plateau
- 0..1 "corresponds to" relation with a level-0 phase of the same name
- 0..1 "established by" relation with a decision

### Gap

The difference between two plateaus: the elements to add, to change and to retire. Much of a gap can be computed by comparing the two plateaus; it is declared when it needs a name, a description and someone to close it.

A `retired` element names its **successor** when it has one: the element of the target plateau that takes over what it did, such as the system that now realizes its bounded contexts or the schema that now holds its data. The successor is stated on the gap, not on the element, so that an element carries no time of its own: between two other plateaus, the same system may be kept. The [disposition](#system) of a system is the only exception: it is a decided position, like a ring of the radar. A retired element with no successor is switched off, not replaced.

A declared gap may carry an **impact** and an **effort**, each scored from 1 to 5: how much closing it matters to the goals it serves, and how much work it takes. They are inputs to the decision that launches or orders initiatives, not a plan.

A level-0 hotspot is neither a gap nor a decision. It records where operating a system is fragile today, while a gap is a difference between two states and a decision is a choice. A gap that removes a hotspot, or a decision taken because of one, may cite it in its description.

Relations:
- 1..1 "from" relation with a plateau
- 1..1 "to" relation with a plateau
- 0..n "concerns" relation with elements, each marked `added`, `changed` or `retired`; a `retired` one with a 0..1 "succeeded by" relation with an element of the target plateau
- 0..n "closed by" relation with initiatives
- 0..1 "established by" relation with a decision

### Initiative

A body of work that moves the architecture from one plateau toward the next. An initiative is where the enterprise model hands over to the rest of the Specy pipeline: it is specified by one or more products (`.prd`), from which requirements, domain models and architectures follow.

An initiative has an **origin**:

| Origin | Need | Serves a goal |
|---|---|---|
| `fundamental` | permanent, independent of the current strategy | no |
| `strategic` | dictated by the current strategy | yes |
| `local` | tactical, specific to an org unit | not necessarily |
| `urgent` | unforeseen: an incident, a regulation, a competitor | no |
| `architectural` | improve the landscape of systems | no |

Only a `strategic` initiative follows from the strategy of the moment. Requiring a goal of every initiative would reject a good part of a real portfolio: retiring a `hold` technology serves no goal, and nobody on the business side will ask for it.

An initiative also has a **status**: `planned` (the idea is retained), `approved` (the options are being studied), `funded` (work may start), `completed` or `cancelled`. Its sponsor is an [ownership](#ownership) with the role `sponsor`.

Relations:
- 0..n "closes" relation with gaps
- 0..n "serves" relation with goals (at least one for a `strategic` initiative)
- 0..n "improves" relation with capabilities
- 0..n "depends on" relation with other initiatives
- 1..n "has" relation with milestones
- 0..n "specified by" relation with products (`.prd`)
- 0..n "contributed to by" relation with enablers
- 0..n "introduces" relation with waivers
- 0..n "remediates" relation with waivers
- 0..n "trials" relation with technologies and practices (on the `trial` ring)
- 1..1 "owned by" relation with a team (through an ownership)

### Milestone

A dated checkpoint of an initiative. A milestone has a **date** and states what is true once it is reached: a plateau attained, a gap closed, and the measurable value delivered by then — its contribution to a [metric](#metric), the value that metric should show at that date. Once the date has passed, the milestone also keeps the **observed value**: the difference between what was expected and what happened is what an initiative learns. A milestone should make at least one such contribution: an initiative earns trust through increments that can be measured, not only through dates that are met. A product's [release](#release) is the product-side counterpart; a milestone may name the releases that deliver it.

Relations:
- 1..1 "belongs to" relation with an initiative
- 0..1 "reaches" relation with a plateau
- 0..n "contributes" relation with metrics, each with the value expected at the milestone's date and, once that date has passed, the value observed
- 0..n "delivered by" relation with releases (`.prd`)

### Enabler

An item of a product's backlog that prepares the architecture the next features will need. An enabler has a **kind**:

| Kind | Meaning | Ends with |
|---|---|---|
| `spike` | a study: the team does not know yet, and tests (a proof of concept, a measurement) | an answer, which informs a decision |
| `technical-story` | a construction | a change of the architecture |

An enabler also has a **state**, `open` or `done`, read from the backlog.

An enabler is to a release what an initiative is to a plateau, at a smaller scale. It lives in the team's backlog, and this metamodel references it by the identifier it has there; no Specy language describes it. Features stay in the `.prd`.

A backlog item that has none of the relations below, apart from its product and its release, is a task like any other, and this metamodel ignores it. That limit keeps the model away from a project-management tool.

Relations:
- 1..1 "belongs to" relation with a product
- 0..1 "planned in" relation with a release
- 0..n "informs" relation with decisions (for a `spike`)
- 0..n "trials" relation with technologies and practices
- 0..n "contributes to" relation with initiatives
- 0..n "remediates" relation with waivers
- 0..n "restores" relation with fitness functions (those whose verdict is `fail`)
- 0..n "touches" relation with elements

---

## View

A selection of elements of the model, shown to an audience to answer a question. The metamodel aims at a complete repository; a view is where one chooses what to show. A model is only useful if it helps answer a question or decide better, and a view with no reader ends up as paperwork.

A view has:
- **question**: what it answers ("Which capabilities should we invest in next year?").
- **audience**: who reads it (business leadership, the teams, the architects).
- **content**: the kinds of element and relation it shows. Two or three kinds of relation are usually enough.
- **level**: a view stays at a single level of abstraction.

A view is computed, never kept by hand: it is written as a query over the model.

Relations:
- 1..n "shows" relation with element kinds
- 0..1 "owned by" relation with a team (through an ownership)

The views this metamodel can compute. The audiences are a proposal; each enterprise sets its own.

| View | Question | Audience | Shows |
|---|---|---|---|
| Technology radar | What do we build with, and how do we work? | the teams | technologies and practices, by category and by ring |
| Debt register | Where do we depart from what is asked, and when do we get out of it? | the architects, the owners of the elements | waivers, gaps established by a decision, `hold` uses, `deprecated` patterns |
| Blast radius | Who is affected if this system goes down? | operators, the teams | systems, their dependencies with their criticality, ownerships |
| Capability heat map | Which capabilities should we invest in? | business leadership | priority capabilities, the goals that require them, the initiatives that improve them |
| Roadmap | What changes, when, and in what order? | leadership, sponsors | initiatives by capability, with their origin, status, sponsor, dependencies and milestones |
| System portfolio | What do we do with each system? | the architects, sponsors | systems by capability, with their disposition |
| Technology reference model | Which technology for which technical function? | the teams, the architects | technologies by technical capability, with their ring and end of support |
| Fitness function dashboard | Does the product keep the qualities chosen for it? | the product's team | the fitness functions of a product: reference value, target, failure threshold, latest measurements |
| Architecture backlog | What is the team preparing, and for which release? | the product's team | enablers by release, with what each one prepares |
| Team API | What does this team provide, and how do we work with it? | the other teams | its mission, its commitments, the elements it owns, the APIs of its systems, its interactions, the practices it follows |

---

## Checks this metamodel enables

Each of these is a query over the enterprise model and the Specy models it references. They are candidate built-in rules, except the eight marked as a report or a derivation, which compute a view instead of passing or failing.

| Check | Packages |
|---|---|
| Every goal not refined into sub-goals is measured by at least one metric with a baseline and a target value | Strategy |
| Every leaf `business` capability is realized by at least one subdomain; every leaf `technical` capability by at least one system in the target plateau | Strategy, Domain, System |
| Every system realizes a bounded context or a technical capability | System, Domain, Strategy |
| Every `core` and `supporting` subdomain is modeled by at least one bounded context in the target plateau | Domain, Transformation |
| Every bounded context, every system and every product has exactly one owner | Organization, Domain, System, Product |
| Every rule and every fitness function has exactly one owner | Organization, Governance |
| A `core` subdomain is owned by a `stream-aligned` team | Organization, Domain |
| The mode of every interaction agrees with the context-map pattern between the contexts of the two teams | Organization, Domain |
| Two teams whose systems depend on each other have a declared interaction | Organization, System |
| A team that follows a practice owns elements of the kind that practice produces, created or reviewed within the period the enterprise sets | Organization, Governance |
| Every product is realized by at least one system in the target plateau | Product, System, Transformation |
| Every system that realizes a product is owned by a team that delivers that product, or by a team that is part of one of them | Product, System, Organization |
| Every `contributor` team of a product owns at least one system that realizes it (`should`) | Product, System, Organization |
| Every characteristic a product prioritizes is protected by at least one fitness function about its elements | Product, Governance |
| Every technology or practice a product retains outside the `adopt` ring is established by a decision, trialled or covered by a waiver | Product, Governance |
| Every schema has a system of record: an aggregate, or lineage leading to one | Data, Domain |
| A schema mastered by an aggregate belongs to the system that realizes the aggregate's context and masters the aggregate; no other system masters it at level 0 | Data, Domain, System |
| Classification propagates along lineage: the sensitivity level as a maximum, the personal marker as soon as one source has it | Data |
| A lineage between schemas of two different systems is explained by a flow between those systems | Data, System |
| *Report:* the blast radius of a system, as level 0 computes it, read through ownership — the teams whose systems go down with it — and extended along `degraded` dependencies to the systems that lose service, with the unstated dependencies on the way | System, Organization |
| *Derived:* the platforms — the systems owned by a `platform` team whose `enterprise`-visible APIs are `self-service` and consumed by two or more other systems | System, Organization |
| No new dependency on a `maintain` or `retire` system without a waiver | System, Governance |
| A `retire` system is absent from the target plateau; a system absent from the target plateau is `retire` | System, Transformation |
| A `critical` dependency of a system on a system of slower cadence is a finding | System |
| *Derived:* the legacy systems — those with a technology that is `hold` or out of support, and that still realize a bounded context or a capability of the target plateau | System, Governance, Transformation |
| Every rule refines a principle; every `must` rule has a fitness function, and no element of the baseline stays `not-assessed` against it | Governance |
| Every `must` rule is enabled by at least one `proven` pattern, `adopt` practice or system | Governance, System |
| *Derived:* the enforcement mode of every rule (by decree, by infrastructure, at run time, by anticipation) | Governance |
| Every fitness function verifies a rule or protects a characteristic; with no rule, it says which elements it is about | Governance |
| A fitness function that evaluates a metric gives a reference value, a target and a failure threshold | Governance, Strategy |
| A fitness function with no rule that stays at `fail` beyond the period the enterprise sets is restored by an enabler planned in a release | Governance, Transformation, Product |
| No violation stands beyond its rule's remediation window, counted from the date it was first found, without a waiver | Governance |
| Every container's technology, and every system's runtime, is `adopt`, or `trial` and trialled by an initiative, or its use is waived | System, Governance, Transformation |
| Every technology and every practice states its success criteria | Governance |
| No `adopt` technology is past its end of support | Governance |
| Every `adopt` technology is used by at least one container, or followed by at least one API or schema | Governance, System, Data |
| *Report:* the `adopt` technologies that fill the same technical capability | Governance, Strategy |
| Every practice, and every `adopt` technology, has exactly one owner | Organization, Governance |
| Every `hold` technology or practice names its successor, or an initiative retires its uses | Governance, Transformation |
| Every principle, rule, pattern, practice and technology was reviewed within the period the enterprise sets | Governance |
| Every waiver in force has a rule, an element, an `accepted` decision that grants it and an expiry in the future | Governance |
| No waiver is about a rule that is not waivable; a `major` waiver is granted by a decision of `org-unit` or `enterprise` scope | Governance |
| The initiative that remediates a waiver has a milestone dated on or before the waiver's expiry | Governance, Transformation |
| *Report:* the debt register — the waivers in force, the gaps established by decisions, the uses of `hold` technologies and practices, the applications of `deprecated` patterns — each with its owner and its expiry or initiative | Governance, Transformation |
| A decision is decided by the owner of the elements it affects, or by a common ancestor of their owners; otherwise it escalates, and its declared scope is not narrower than the derived one | Governance, Organization |
| A `one-way` decision lists at least two alternatives and at least one consulted team | Governance |
| A decision that establishes a gap or a target plateau lists the status quo among its alternatives | Governance, Transformation |
| No decision stays `proposed` beyond the period the enterprise sets, nor `proposed` or `deferred` after its "decide by" date; a `deferred` decision has that date | Governance |
| The option a decision chooses states at least one drawback; a `one-way` decision states its assumptions | Governance |
| Every `spike` enabler that is done informs at least one decision | Transformation, Governance |
| Every gap between the baseline and the first plateau that follows it is closed by an initiative | Transformation |
| Every initiative serves a goal or improves a capability, unless it is `architectural` or `urgent` | Transformation, Strategy |
| Every `architectural` initiative closes a gap, remediates a waiver or retires the uses of a `hold` technology | Transformation, Governance |
| Every `funded` initiative has a sponsor | Transformation, Organization |
| Every element of the baseline that is absent from the first plateau that follows it has an initiative retiring it | Transformation |
| A plateau whose horizon is beyond the period the enterprise sets lists no container, API or schema (`should`) | Transformation |
| *Report:* at each past milestone, the expected value of the metric and the value observed | Transformation, Strategy |
| *Report:* the goals measured only by `proxy` metrics | Strategy |
| A system retired by a gap whose bounded contexts or technical capabilities are still in the target plateau names a successor that realizes them | Transformation, System, Domain, Strategy |
| Every element of the baseline was verified within the period the enterprise sets | Transformation |
| An extracted element that contradicts a declared one is a finding | Transformation |
| Every view states its question and its audience | View |

## Relationship to the other Specy metamodels

| Concept | Scope | Described by | Status |
|---|---|---|---|
| Enterprise | enterprise | `.domain` `organization`; `.arch` level-0 `organization` | exists — same element, by name |
| Goal, Capability, Value Stream, Metric | enterprise | this metamodel | new |
| Team, Ownership, Interaction | enterprise | this metamodel | new |
| Product, Release | product | `.prd` `product` and `release` | exist — the owner and contributors, the systems that realize the product, the enterprise goals it contributes to, the milestones a release delivers and its MVP mark are new |
| Subdomain | bounded context | `.domain` `subdomain`, at organization scope; a context's `models` | exists — the `.domain` file has no reference back to capabilities |
| Bounded Context, Aggregate | bounded context | `.domain` | exists |
| System | bounded context | `.arch` level-0 `system`, with `realizes context`, `masters` and `handles` | exists — the portfolio is the set of level-0 systems; disposition, cadence and a black box's runtime are new |
| Container | bounded context | `.arch` `container`, in a detailed system | exists |
| API | bounded context | `.arch` `interface` and `channel`; consumers from level-0 `dependency` and `flow` | exists — a view over those that cross a system boundary; visibility and access mode are new; criticality is on the `dependency` |
| Schema | bounded context | `.dataop` `struct`; `.arch` `struct` and message type | exists — classification (a sensitivity level and a personal marker) and retention are new |
| Lineage | bounded context | `.dataop` `derives from` clause of a struct | exists — a level-0 flow `carries X as Y` is its concept-level precedent |
| Principle, Rule, Fitness Function, Architecture Characteristic, Pattern, Decision, Waiver, Technology, Practice | enterprise | this metamodel | new |
| Plateau, Gap, Initiative, Milestone | enterprise | this metamodel | new — a plateau may correspond by name to a level-0 `phase` |
| Enabler | product | the backlog of the product's team | new — no Specy language describes a backlog; the enabler is referenced by its identifier there |
| View | enterprise | this metamodel | new |

Links to the other Specy metamodels, for the concepts this metamodel describes itself or reads across files:

| This metamodel | Other metamodel | Link |
|---|---|---|
| Capability (`business`) | Domain `subdomain` | a business capability is realized by subdomains, stated from the capability side |
| API "consumed by" | Architecture level-0 `dependency` and `flow` | derived from the dependencies and their flows, each with its dependency's `criticality` |
| Lineage | Architecture level-0 flow `carries X as Y` | the flow is the concept-level precedent; a `derives from` clause may name it with `via` |
| Technology | Architecture `technology` of containers and bought systems | resolved by name; a detailed system's runtime is read from its containers |
| Plateau | Architecture level-0 `phase` | same name; a phase says how a flow is carried, a plateau what exists |
| Gap, Decision | Architecture level-0 `hotspot` | a hotspot is neither; a gap or a decision may cite it in its description |
| Goal | PRD `goal` | a product goal contributes to an enterprise goal |
| Product | PRD `product` | same element, by name; the vision is read from the `.prd` |
| Initiative | PRD `product` | an initiative is specified by products |
| Release, Milestone | PRD `release` | a release is the same element, by name; a milestone is delivered by releases |
| Rule | SysReq organization-scoped NFR | a rule may derive from a cross-cutting requirement |
| Architecture Characteristic | SysReq NFR | an NFR is a characteristic with an expected level and a perimeter |

## Mapping to ArchiMate

| ArchiMate | This metamodel | Notes |
|---|---|---|
| Goal, Outcome | Goal | one concept; its metrics, with their baseline and target values, make it an outcome |
| Capability | Capability | ArchiMate's capability is business-level; a `technical` capability is closer to an application or technology service |
| Value Stream | Value Stream | stages are capabilities only; no value items, no actors |
| Principle | Principle | |
| Requirement, Constraint | Rule | always checkable; has a severity, a risk, a remediation window and, when there is one, the regulation or standard it complies with |
| Business actor, Business role | Team, Ownership | role is a property of the ownership link |
| Application component | System, Container | the two C4 levels |
| Application interface | API | |
| Data object | Schema | |
| System software | Technology | partial: System software is a deployed product, a Technology a catalogue entry with a kind and a ring; a `library` is closer to an artifact |
| Plateau, Gap | Plateau, Gap | same meaning |
| Work package | Initiative | |
| Implementation event, Deliverable | Milestone | |
| Product | Product | to be checked: ArchiMate's product groups services and a contract, offered as a whole |
| Viewpoint | View | ArchiMate's viewpoint is a mechanism of the language, not an element of the model; it serves the same purpose: choosing what is shown, and to whom |
| *to be checked* | Release, Enabler, Interaction, Architecture Characteristic | possible matches, not verified: Deliverable for a release, Work package for an enabler, Business collaboration for an interaction |
| *no equivalent* | Subdomain, Bounded Context, Aggregate | ArchiMate has no model-boundary concept |
| *no equivalent* | Fitness Function, Decision, Waiver, Pattern, Practice | governance is outside ArchiMate's language; a pattern is at most a reusable model fragment, and a practice at most, loosely, a business process — it names what teams routinely do, without the steps, actors and flows a process has |
| *no equivalent* | Metric | ArchiMate carries a measure only as a property of a goal, an outcome or an assessment |
| *no equivalent* | Lineage | expressible only as a generic flow or access relation |
| Node, Technology service, Business process, Driver, Stakeholder, … | *out of scope* | |

## Worked example

Illustrative syntax only — no grammar exists yet for this layer.

```
enterprise Lendwell :: "Consumer and business lending" {
  // the organization Lendwell of lendwell.domain and lendwell.arch: subdomains, contexts,
  // systems, dependencies (with their criticality) and flows are read from there, not restated

  // strategy
  metric DecisionLeadTime :: "Share of consumer applications decided in under 10 minutes, per calendar month" {
    unit "%"  source "DecisionEngine decision log"  frequency monthly  kind lagging  nature direct
  }
  goal "Decide consumer loans in minutes" {
    measure DecisionLeadTime baseline "41%" on 2026-06-30 target "80%"   // the key result
    horizon 2027-12-31
    requires "Underwrite a loan"
  }
  capability "Originate loans" business {
    capability "Verify identity"     realized-by IdentityVerification
    capability "Underwrite a loan"   realized-by Underwriting  investment-priority
    capability "Disburse a loan"     realized-by Disbursement
  }
  capability "Deliver notifications" technical realized-by NotificationHub   // a system, no subdomain
  capability "Carry messages between systems" technical realized-by EventBus
  value-stream "Lend to a consumer" {
    trigger "A consumer applies for a loan"
    outcome "The loan is paid out"
    stages "Verify identity" -> "Underwrite a loan" -> "Disburse a loan"
  }

  // domain and data: written in the bounded-context models, not here
  //   lendwell.domain    subdomain Underwriting core
  //                      subdomain IdentityVerification generic   (no context: a bought provider, through an SPI)
  //                      subdomain Disbursement supporting
  //                      LoanDecisioning, CreditScoring and LoanApplication each state models Underwriting
  //   lendwell.arch      LegacyScoring realizes context CreditScoring; DecisionEngine realizes LoanDecisioning,
  //                      and CreditScoring once LegacyScoring is retired
  //   reporting.dataop   struct DecisionReport { … derives from { decisioning.CreditDecision via "flow 7" } }

  // organization
  team Decisioning stream-aligned {
    owner of product OnlineCredit
    owner of LoanDecisioning, CreditScoring
    owner of DecisionEngine, LegacyScoring        // level-0 systems of lendwell.arch
    sponsor of INIT-012
    steward of CreditDecision        // a schema
    owner of DecisionLeadTime        // a metric
    owner of "Decide consumer loans in minutes"   // a goal
    owner of fitness "decision-in-ten-minutes"
    follows PRAC-003                 // a practice
  }
  team BorrowerJourney stream-aligned {
    contributor of product OnlineCredit
    owner of LoanApplication
    owner of BorrowerPortal
  }
  team CorePlatform platform {
    owner of NotificationHub, EventBus, PAT-003, PRAC-003, INIT-013
    owner of technology "Kafka", technology "CloudEvents", technology "Argo Rollouts"   // adopt entries have an owner
  }
  team ArchitectureGuild enabling {
    owner of PRIN-002, PRIN-004, RULE-007, RULE-009, fitness "sync-across-contexts"
    owner of characteristic "Response time"
  }
  interaction Decisioning with CorePlatform x-as-a-service about NotificationHub

  // product: vision, features and product goals are in online-credit.prd
  product OnlineCredit {
    // owner Decisioning, contributor BorrowerJourney: each owns one of the two systems.
    // NotificationHub is not one of them: the product consumes it
    realized-by DecisionEngine, BorrowerPortal
    contributes-to "Decide consumer loans in minutes"
    prioritizes characteristic "Response time"
    retains technology "Kafka"
    release "2027.1" 2027-Q1 {
      delivers milestone "Scoring rules migrated"
      contains "Measure the end-to-end lead time of scoring events", "Replace the ScoreLookup call with a subscription"
    }
  }

  // systems: only what the landscape does not say
  system DecisionEngine  disposition invest  cadence weekly
  system BorrowerPortal  disposition invest  cadence weekly
  system NotificationHub disposition reuse                   // its enterprise API is self-service
  system EventBus        disposition reuse
  system LegacyScoring   disposition retire  cadence half-yearly
    // legacy, by derivation: it uses IBM MQ (hold), and the context it realizes stays in the target.
    // DecisionEngine -> LegacyScoring is degraded, thanks to the manual review; critical, it would be a finding

  // governance
  characteristic "Response time" :: "The time a user waits for an answer"
  PRIN-002 "Bounded contexts are loosely coupled" {
    rationale "A context must be changeable and deployable without its neighbours"
    implications "Integration is asynchronous; data is copied, with lineage"
  }
  RULE-007 "No synchronous connector between bounded contexts" refines PRIN-002 {
    applies-to connector where "ends are in different bounded contexts"
    severity must  remediation-window 30d  scope enterprise  waivable
    risk "An outage or a slow release of one context stops its neighbours"
    verified-by fitness "sync-across-contexts" target model automated preventive at design on-change
  }
  PAT-003 "Event integration between contexts" enables RULE-007 {
    problem  "A context needs another context's data or reactions without calling it"
    solution "Publish domain events through an outbox on a channel; the consumer keeps a read-only entity"
    form template  status proven
    applied-by DecisionEngine.DecisionEvents          // a channel of lendwell.arch
  }
  technology "Kafka" component messaging adopt {
    success "Events reach their consumers in under a second at p99, with none lost"
    fills "Carry messages between systems"
  }
  technology "IBM MQ" component messaging hold succeeded-by "Kafka" {     // LegacyScoring still uses it
    success "No new queue; none left once LegacyScoring is switched off"
    fills "Carry messages between systems"            // no duplicate: only Kafka is adopt
  }
  technology "CloudEvents" interface messaging adopt {
    success "Every event exchanged between two contexts follows this format"
    followed-by DecisionEngine.DecisionEvents
  }
  technology "Argo Rollouts" component delivery adopt {
    success "Every production release is promoted or aborted with no manual step"
  }
  ADR-031 "Keep the synchronous call to LegacyScoring until it is retired" accepted 2026-09-14 {
    trigger technical-constraint
    assumes "LegacyScoring is switched off by 2027-06-30"
    alternatives {
      "Keep the synchronous call"         :: "no work on a system due to go; RULE-007 is violated until mid-2027"
      "Put an event adapter in front now" :: "complies at once; three months of work thrown away at retirement"
    }
    decided-by Decisioning
    consulted  CorePlatform, ArchitectureGuild
    scope team  reversibility two-way
    grants WVR-004                   // the accepted debt is a waiver, not a line in the consequences
  }
  WVR-004 exempts-from RULE-007 {
    applies-to DecisionEngine.ScoreLookup -> LegacyScoring
    importance moderate
    expires 2027-06-30
    remediated-by INIT-012           // its last milestone falls on the expiry, not after it
    compensating "ScoreLookup times out after 2 s and sends the application to manual review"
  }
  // a fitness function with no rule: it protects what the team chose
  fitness "decision-in-ten-minutes" protects "Response time" about DecisionEngine {
    target runtime  automated detective at run continuously
    evaluates DecisionLeadTime reference "41%" target "80%" fail-below "41%"
  }
  // a second rule, met by a practice rather than a pattern
  PRIN-004 "A failed change reaches few users" {
    rationale "Most incidents follow a change; their cost grows with the users the change reaches first"
    implications "Releases are gradual and watched; rolling back is automatic, not a decision"
  }
  RULE-009 "Production releases are progressive" refines PRIN-004 {
    applies-to container
    severity should  remediation-window 90d
    risk "A faulty release reaches every user at once"
  }
  PRAC-003 "Progressive rollout" serves PRIN-004 enables RULE-009 {
    statement "A release reaches 1%, then 10%, then all users, and is rolled back automatically when its error rate crosses a threshold"
    uses "Argo Rollouts"
    category delivery  ring adopt
    success "A faulty release reaches under 5% of users before it is rolled back"
  }

  // transformation
  plateau Today    baseline revision "a1c9e04"   // members, provenance and verified-on read from the models
  plateau Mid2027  target follows Today {
    horizon 2027-06-30  perimeter "Originate loans"
    DecisionEngine, LoanDecisioning, CreditScoring    declared
    NotificationHub                    extracted verified-on 2026-09-30   // kept from the baseline
    // …
  }
  gap "Scoring consolidation" :: "Also removes the ManualRescoring hotspot of LegacyScoring"
      from Today to Mid2027 impact 4 effort 3 {
    retired LegacyScoring succeeded-by DecisionEngine
    changed LoanDecisioning
  }
  INIT-012 "Retire legacy scoring" strategic funded {
    closes "Scoring consolidation"
    serves "Decide consumer loans in minutes"
    improves "Underwrite a loan"
    specified-by OnlineCredit
    milestone "Scoring rules migrated" 2027-03-31 contributes DecisionLeadTime "65%"   // observed value: once the date has passed
    milestone "Legacy scoring switched off" 2027-06-30 reaches Mid2027 contributes DecisionLeadTime "80%"
  }
  INIT-013 "Switch off IBM MQ" architectural planned {     // serves no goal: it retires the uses of a hold technology
    depends-on INIT-012
    milestone "No IBM MQ queue left" 2027-09-30
  }
  enabler "Measure the end-to-end lead time of scoring events" of OnlineCredit spike open
    informs "How the synchronous call is replaced"         // a decision still to take
  enabler "Replace the ScoreLookup call with a subscription" of OnlineCredit technical-story open
    remediates WVR-004  contributes-to INIT-012  touches DecisionEngine.ScoreLookup -> LegacyScoring

  view "Capability heat map" for "business leadership" :: "Which capabilities should we invest in for 2027?" {
    shows capability, goal, initiative
  }
}
```

The example shows the loop the packages are designed for. A rule fails on one connector; a decision weighs two alternatives and records the debt it accepts as a waiver with an expiry; the waiver names the initiative that removes the violation; that initiative closes a gap between two plateaus and moves the goal's metric milestone by milestone. On the enablement side, the pattern that enables the rule shows the team what the integration will look like once the waiver expires, and the practice that enables RULE-009 meets a rule through what teams do, not through the shape of an element.

The product ties all of it to what the user receives: a fitness function measures the quality the team chose to protect, without waiting for an enterprise rule, and an enabler removes the waiver a decision had granted. The assumption of ADR-031 says when that decision expires: if INIT-012 slips, it comes back for review before WVR-004 runs out. INIT-013 serves no goal, and the model accepts it because it states its origin. Nothing in the example restates the detailed models: subdomains, systems, dependencies, flows and lineage are referenced by name.

## Open questions

Resolved:

1. **Capability and subdomain.** Keep both: a subdomain groups leaf business capabilities and carries the strategic classification, and a capability has a `kind` — a `technical` one is realized by systems, without a subdomain.
2. **Where the new bounded-context concepts live.** Where the people who know them already write: subdomains in `.domain`, products and releases in `.prd`, lineage in `.dataop` (`derives from`), and dependency criticality on the level-0 `dependency`. This metamodel references them and hosts none.
3. **One file or several.** Several, one per package owner — strategy, organization, governance, transformation — so that each is reviewed and approved by those who own it.
4. **How a plateau selects elements.** The baseline by a revision of the repository that holds the models; a target or transition plateau by explicit membership.
5. **Goal naming.** Keep **Goal**, as in ArchiMate; its measure is the key result of an OKR, and the PRD `goal` is told apart by scope.
6. **Rule language.** A rule is prose; the executable query belongs to the fitness function that verifies it.

Open:

7. **Element references.** A syntax for pointing into another Specy file (`DecisionEngine.ScoreLookup -> LegacyScoring` above) has to be defined once and shared by rules, waivers, ownerships, gaps, plateaus and pattern applications. Level 0's concept references (`Finance.Invoice`) and its cross-system endpoints (`System.Container[.Interface]`) are a starting point.
8. **Where a pattern's application is stated.** A `proven` pattern needs at least one element that applies it. Stated here (`applied-by`), it is one more list to keep current from outside the models. Stated on the element, in the `.arch` or `.dataop` file, it would be the first structured reference from a bounded-context model up to this layer — the kind of reference subdomains were placed to avoid. A third way keeps the claim beside the element but outside the grammar, as a comment-level tag like `// source:` that names the pattern. `applied-by` is then derived from the tags, and the pattern's fitness function checks each claim against the element instead of taking it on trust.
9. **Declared attributes on concepts this layer does not host.** The convention requires an attribute a rule reads to be declared on its concept. For concepts authored in `.domain`, `.arch` or `.dataop`, does that mean adding the attribute to their metamodel, or may this layer declare attributes on concepts it only references?
10. **The latest additions.** Six concepts (Product, Release, Enabler, Architecture Characteristic, Interaction, View) and the attributes that came with them are taken from a reading of the Continuous Architecture practices, Kotusev and Hohpe. Each remains to be confirmed or withdrawn on a case study.
11. **The number of checks.** The list has grown from thirty-six to sixty-two candidate checks. Kotusev and Hohpe both warn against governance that is too heavy. Which ones make the useful minimum?
12. **One product, one owner?** A product delivered by several teams keeps a single `owner` here, and the other teams are `contributor`. Consistency with the systems goes through ownership: the owners of the systems that realize the product are the teams that deliver it. The alternative is to allow several owners for a product, at the price of an exception to "an element has at most one `owner`".
13. **Where enablers live.** The enabler is the only concept below enterprise scope with no Specy file behind it. Either it stays a reference into a team's backlog, or `.prd` gains it beside `release`.

## Concepts and relations

This section is the metamodel in two tables: every concept, and every relation between two concepts. It restates what the sections above define and adds nothing to them; where the two differ, the sections above are right and the table is to be corrected. The tables are the source of the metamodel's outline, `ENTERPRISE-ARCHITECTURE-METAMODEL.outline.yaml`, which `outline.py` generates and checks ([SPEC-FORMAT.md](SPEC-FORMAT.md), What the format asks of a metamodel).

### Concept table

A concept with no keyword is abstract: an element is an instance of one of the concepts that specialize it.

| Concept | Keyword | Specializes | Statuses |
|---|---|---|---|
| [Enterprise](#enterprise) | `enterprise` | | |
| [Goal](#goal) | `goal` | | |
| [Capability](#capability) | `capability` | | |
| [Value Stream](#value-stream) | `value stream` | | |
| [Metric](#metric) | `metric` | | |
| [Team](#team) | `team` | | |
| [Ownership](#ownership) | `ownership` | | |
| [Interaction](#interaction) | `interaction` | | |
| [Product](#product) | `product` | | |
| [Release](#release) | `release` | | |
| [Subdomain](#subdomain) | `subdomain` | | |
| [Bounded Context](#bounded-context) | `bounded context` | | |
| [Aggregate](#aggregate) | `aggregate` | | |
| [System](#system) | `system` | | |
| [Container](#container) | `container` | | |
| [API](#api) | `api` | | |
| [Schema](#schema) | `schema` | | |
| [Lineage](#lineage) | `lineage` | | |
| [Principle](#principle) | `principle` | | |
| [Rule](#rule) | `rule` | | |
| [Fitness Function](#fitness-function) | `fitness function` | | |
| [Architecture Characteristic](#architecture-characteristic) | `architecture characteristic` | | |
| [Pattern](#pattern) | `pattern` | | `candidate`, `proven`, `deprecated` |
| [Decision](#decision) | `decision` | | `proposed`, `deferred`, `escalated`, `accepted`, `rejected`, `superseded` |
| [Waiver](#waiver) | `waiver` | | |
| [Technology](#technology) | `technology` | | `adopt`, `trial`, `assess`, `hold` |
| [Practice](#practice) | `practice` | | `adopt`, `trial`, `assess`, `hold` |
| [Plateau](#plateau) | `plateau` | | |
| [Gap](#gap) | `gap` | | |
| [Initiative](#initiative) | `initiative` | | `planned`, `approved`, `funded`, `completed`, `cancelled` |
| [Milestone](#milestone) | `milestone` | | |
| [Enabler](#enabler) | `enabler` | | `open`, `done` |
| [View](#view) | `view` | | |

### Relation table

One row reads: one *From* has *Multiplicity* *To* through *Relation*. A `containment` is stated by nesting an element in its container; an `association` is a relation whose cardinality the model itself states; a `link` is a plain reference. `(any)` stands for every concept of this metamodel, and `layer:Concept` for a concept of another one.

| From | Relation | To | Multiplicity | Kind |
|---|---|---|---|---|
| Enterprise | `contains` | Goal, Capability, Team, Plateau | 1..n | containment |
| Enterprise | `contains` | Value Stream, Metric, Product, Architecture Characteristic, Principle, Pattern, Technology, Practice, Decision, View | 0..n | containment |
| Capability | `contains` | Capability | 0..n | containment |
| Team | `contains` | Ownership | 0..n | containment |
| Product | `contains` | Release, Enabler | 0..n | containment |
| Bounded Context | `contains` | Aggregate | 0..n | containment |
| System | `contains` | Container | 0..n | containment |
| Initiative | `contains` | Milestone | 1..n | containment |
| Enterprise | `corresponds-to` | domain:Organization, architecture:Organization | 0..1 | link |
| Goal | `refined-into` | Goal | 0..n | link |
| Goal | `measured-by` | Metric | 0..n | link |
| Goal | `requires` | Capability | 0..n | link |
| Capability | `realized-by` | Subdomain, System | 0..n | link |
| Value Stream | `has-stage` | Capability | 1..n | link |
| Value Stream | `measured-by` | Metric | 0..n | link |
| Team | `follows` | Practice | 0..n | link |
| Team | `part-of` | Team | 0..1 | link |
| Ownership | `of` | Goal or Capability or Value Stream or Metric or Subdomain or Bounded Context or System or Container or API or Schema or Principle or Rule or Fitness Function or Pattern or Decision or Technology or Practice or Initiative or Product or Architecture Characteristic or View | 1 | link |
| Interaction | `joins` | Team | 2..2 | link |
| Interaction | `about` | (any) | 0..n | link |
| Product | `corresponds-to` | prd:Product | 0..1 | link |
| Product | `realized-by` | System | 0..n | link |
| Product | `contributes-to` | Goal | 0..n | link |
| Product | `prioritizes` | Architecture Characteristic | 0..n | link |
| Product | `retains` | Technology, Practice | 0..n | link |
| Release | `corresponds-to` | prd:Release | 1 | link |
| Release | `follows` | Release | 0..1 | link |
| Release | `delivers` | Milestone | 0..n | link |
| Subdomain | `corresponds-to` | domain:Subdomain | 1 | link |
| Bounded Context | `corresponds-to` | domain:Bounded Context | 1 | link |
| Bounded Context | `models` | Subdomain | 1..n | link |
| Aggregate | `corresponds-to` | domain:Aggregate | 1 | link |
| Aggregate | `mastered-as` | Schema | 0..n | link |
| System | `corresponds-to` | architecture:System | 1 | link |
| System | `realizes` | Bounded Context | 0..n | link |
| System | `depends-on` | System, architecture:External System | 0..n | link |
| System | `uses` | Technology | 0..1 | link |
| System | `runs-on` | Technology | 0..n | link |
| Container | `corresponds-to` | architecture:Container | 1 | link |
| Container | `uses` | Technology | 0..1 | link |
| API | `corresponds-to` | architecture:Interface or architecture:Channel | 1 | link |
| API | `provided-by` | Container or System | 1 | link |
| API | `exposes` | Schema | 0..n | link |
| API | `follows` | Technology | 0..n | link |
| Schema | `corresponds-to` | data-operation:Struct or architecture:Struct or architecture:Message Type | 1 | link |
| Schema | `follows` | Technology | 0..n | link |
| Lineage | `from` | Schema | 1 | link |
| Lineage | `to` | Schema | 1 | link |
| Lineage | `carried-by` | architecture:Flow or API | 0..1 | link |
| Principle, Rule, Pattern, Technology, Practice, Plateau, Gap | `established-by` | Decision | 0..1 | link |
| Rule | `refines` | Principle | 1..n | link |
| Rule | `enabled-by` | System, Capability | 0..n | link |
| Rule | `derives-from` | sysreq:Requirement | 0..n | link |
| Fitness Function | `verifies` | Rule | 0..n | link |
| Fitness Function | `protects` | Architecture Characteristic | 0..n | link |
| Fitness Function | `about` | (any) | 0..n | link |
| Fitness Function | `evaluates` | Metric | 0..1 | link |
| Pattern | `enables` | Rule | 1..n | link |
| Pattern | `applied-by` | (any) | 0..n | link |
| Decision | `applies` | Principle | 0..n | link |
| Decision | `affects` | (any) | 0..n | link |
| Decision | `triggered-by` | (any) | 0..n | link |
| Decision | `escalated-to` | Team | 0..1 | link |
| Decision | `supersedes` | Decision | 0..1 | link |
| Decision | `decided-by` | Team | 1 | link |
| Decision | `consulted` | Team | 0..n | link |
| Decision | `informed` | Team | 0..n | link |
| Waiver | `exempts-from` | Rule | 1 | link |
| Waiver | `applies-to` | (any) | 1..n | link |
| Waiver | `granted-by` | Decision | 1 | link |
| Waiver | `introduced-by` | Initiative | 0..1 | link |
| Waiver | `remediated-by` | Initiative | 0..1 | link |
| Technology | `succeeded-by` | Technology | 0..1 | link |
| Technology | `fills` | Capability | 0..n | link |
| Practice | `serves` | Principle | 0..n | link |
| Practice | `enables` | Rule | 0..n | link |
| Practice | `uses` | Technology | 0..n | link |
| Practice | `succeeded-by` | Practice | 0..1 | link |
| Plateau | `contains` | (any) | 0..n | link |
| Plateau | `follows` | Plateau | 0..1 | link |
| Plateau | `corresponds-to` | architecture:Phase | 0..1 | link |
| Gap | `from` | Plateau | 1 | link |
| Gap | `to` | Plateau | 1 | link |
| Gap | `concerns` | (any) | 0..n | link |
| Initiative | `closes` | Gap | 0..n | link |
| Initiative | `serves` | Goal | 0..n | link |
| Initiative | `improves` | Capability | 0..n | link |
| Initiative | `depends-on` | Initiative | 0..n | link |
| Initiative | `specified-by` | Product | 0..n | link |
| Initiative | `trials` | Technology, Practice | 0..n | link |
| Milestone | `reaches` | Plateau | 0..1 | link |
| Milestone | `contributes` | Metric | 0..n | link |
| Enabler | `planned-in` | Release | 0..1 | link |
| Enabler | `informs` | Decision | 0..n | link |
| Enabler | `trials` | Technology, Practice | 0..n | link |
| Enabler | `contributes-to` | Initiative | 0..n | link |
| Enabler | `remediates` | Waiver | 0..n | link |
| Enabler | `restores` | Fitness Function | 0..n | link |
| Enabler | `touches` | (any) | 0..n | link |
