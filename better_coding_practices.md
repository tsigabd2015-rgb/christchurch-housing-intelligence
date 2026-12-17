# Coding practices

The pipeline separates source data, scripts, and generated files. Reading the published results, rerunning Step 7, and rerunning the full pipeline are separate tasks, described in [REPRODUCIBILITY.md](REPRODUCIBILITY.md).

- Paths are relative to the repository root and are declared near the top of each script.
- Scripts have a short description and are numbered in execution order.
- Assertions check assumptions that should stop a run when an input changes.
- Source listing files, the tenancy extract, and the national concordance stay on the machine that runs the pipeline. The public repository does not redistribute them. See [README.md](README.md) and [DATA_SOURCES.md](DATA_SOURCES.md).
- Listing-level outputs and SQLite databases stay local.
- The public results are the Step 7 aggregate tables, the Step 7 charts, the methodology note, and the two reports.
