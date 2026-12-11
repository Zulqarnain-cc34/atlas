# atlas

A map of what I have built and worked through. One file per thing, with the
story attached: what it was, when, why I bothered, and what I took from it.

This is for me, later. It is not a portfolio and it is not a tutorial. The
entries are written so they still mean something once the links in them stop
resolving, because in ten years most of them will have.

<!-- index starts -->

## 2026

- [Python from Beginner to Advanced](courses/python-course.md) — course
- [atlas](projects/atlas.md) — project
- [reflex-rockets](projects/reflex-rockets.md) — project
- [NoterPiper](projects/noterpiper.md) — project
- [Mazes](projects/mazes.md) — project
- [Quadtree](projects/quadtree.md) — project
- [chess](projects/chess.md) — project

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
- [LetsChat](projects/letschat.md) — project
- [Neural-Network-From-Scratch](projects/neural-network-from-scratch.md) — project
- [Smart_Rockets](projects/smart-rockets.md) — project
- [julia](projects/julia.md) — project

<!-- index ends -->

## Adding one

```
make new k=project n="Atlas"
```

That creates `projects/atlas.md` from `templates/milestone.md` with this
month's date already in it, opens it in `$EDITOR`, and rewrites the timeline
above when you close it. Kinds are `project`, `course` and `note`.

`make check` fails if the timeline has drifted from the files. Nothing runs
it but you: there is no CI here, on purpose.
