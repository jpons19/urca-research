---
name: source-audit
description: Protocol for checking, citing and auditing scientific literature in these projects. Use whenever adding a reference, quoting a value or equation from a paper, editing a claim attributed to a source, updating REFERENCES.md or VERIFICATION_LOG.md, or comparing what different papers computed.
---

# Source audit protocol

Merged from the urca-research, PINNs, conformal-gravity, neutron-star-cooling and ns-thermal-catalogue rules.

## 1. Before citing

- Verify existence by DOI or arXiv ID (Crossref, arXiv, INSPIRE, ADS, OpenAlex). Reject search hits whose
  title or authors do not match. Never construct a citation from memory.
- Record the version read: arXiv vN, journal volume/pages, or a dated web snapshot.

## 2. Reading levels

Every entry in the project's bibliography (`docs/REFERENCES.md`, or the place its `AGENTS.md` names) carries one level:

| Level | Meaning | Allowed use |
|---|---|---|
| `metadata` | Existence, title, authors, identifier checked | Listing only; no claim about content |
| `section` | The cited section/equation/table read in the primary source | Claims about that part |
| `full` | Read in full | Claims about scope, assumptions, conclusions |

Upgrading a level requires rereading the primary source, logged in the verification log.

## 3. Before editing a scientific claim

1. Read the primary source (not a review, not a later paper's summary).
2. Record the printed page (and PDF page if different), the equation/table/figure number and the URL.
3. If the check is incomplete, say so in the text and leave a `TODO(source)`.
4. Distinguish what the paper calculated from what it discusses qualitatively and from later adaptations.
   Never attribute later conventions, normalizations or branches to the original paper.
5. Keep contradictory published values (ages, atmospheres, fits) side by side; do not homogenise them
   silently. Do not count derived catalogues that inherit the same fit as independent measurements.
6. Separate fact, inference and open question. Overlap between approximations is not proof of double
   counting, and an assumed independence is not proof that corrections multiply.

## 4. Logging

Append a dated entry to the verification log (`docs/VERIFICATION_LOG.md`, or the place the project's `AGENTS.md` names):

```
## <topic> — <date>
Source: <authors, year, identifier, version>. Level reached: <section|full>.
- <claim checked> — <location in source> — <result: confirmed / differs / open>
Not checked: <what remains>.
```

A metadata check (identifiers match) must say explicitly that content was not verified.

## 5. Repository hygiene

- No third-party PDFs in the repository; link them instead.
- Data tables (e.g. CompOSE EOS) may be committed with their provider README and notices, bytes unmodified.
- Retain provider notices for any data that is redistributed.
