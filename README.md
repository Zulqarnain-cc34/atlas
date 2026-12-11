# atlas

A map of what I have built and worked through. One file per thing: what it
was, when, and whatever I had to say about it. Some carry the whole story and
some are a line, which is a finished state and not a gap.

This is for me, later. It is not a portfolio and it is not a tutorial. The
entries are written so they still mean something once the links in them stop
resolving, because in ten years most of them will have.

<!-- index starts -->

## 2026

- [atlas](projects/atlas.md) — project
- [Python from Beginner to Advanced](courses/python-course.md) — course
- [reflex-rockets](projects/reflex-rockets.md) — project
- [NoterPiper](projects/noterpiper.md) — project
- [Mazes](projects/mazes.md) — project
- [chess](projects/chess.md) — project
- [Quadtree](projects/quadtree.md) — project

## 2025

- [Rag_Project](projects/rag-project.md) — project

## 2024

- [rag](projects/rag.md) — project

## 2023

- [Registration_Number_fraud](projects/registration-number-fraud.md) — project
- [Wolframalpha_Langchain](projects/wolframalpha-langchain.md) — project
- [MoleVision](projects/molevision.md) — project
- [SkySwarm](projects/skyswarm.md) — project
- [StyleGenius](projects/stylegenius.md) — project

## 2022

- [Flocking](projects/flocking.md) — project
- [julia](projects/julia.md) — project
- [LetsChat](projects/letschat.md) — project
- [Neural-Network-From-Scratch](projects/neural-network-from-scratch.md) — project
- [Smart_Rockets](projects/smart-rockets.md) — project

<!-- index ends -->

## Adding one

```
make new k=project n="A weekend with sqlite"
```

That creates `projects/a-weekend-with-sqlite.md` from
`templates/milestone.md` with this
month's date already in it, opens it in `$EDITOR`, and rewrites the timeline
above when you close it. Kinds are `project`, `course` and `note`.

`make check` fails if the timeline has drifted from the files. Nothing runs
it but you: there is no CI here, on purpose.
