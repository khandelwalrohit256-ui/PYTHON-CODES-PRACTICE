# Modernization and migration notes

The original repository contained course notes, commented exercises, a large mixed-topic practice script, duplicate guessing-game implementations, two tutorial notebooks, lab materials, data files, binary build outputs and temporary files.

## What changed

- Kept original nonempty Python learning scripts and C++ notes as historical references under `legacy/original-python/`. The original guessing games and lecture code remain available there, including known errors. New focused modules are the tested equivalents for learning.
- Consolidated the guessing games into a single import-safe project. Fixed uninitialized local variables, replay logic, duplicate prompts and invalid/out-of-range inputs.
- Added a tested number explorer, text analyzer and validated CSV student-analysis project based on exercises in the original mixed-topic script.
- Corrected Gregorian leap-year logic, handling of negative/zero number inputs, the distinct second-largest case, and OOP validation and operator behavior in the new modules.
- Revised both notebooks instead of claiming historical output correctness. Corrected reshape demonstrations, memory comparisons, Pandas assignment and grouping, mixed-type replacement, misleading percentages and row updates. Added assertions; replaced personally named examples with synthetic labels where applicable; cleared stale outputs.
- Added a standard-library test suite, dependency list, GitHub Actions workflow, practice exercises and root documentation.

## Cleanup decisions

Removed four tracked compiled artifacts (two Python bytecode files and two Windows executables), three empty placeholders, and the previously tracked contact-list text file from the proposed tree. The temporary editor script is retained as historical source because it includes a set exercise. Original CSV practice files and the coursework document are retained as historical materials; their source, privacy and redistribution rights have not been verified. Do not run or distribute these materials without checking them.

Git history retains earlier versions: removal from the active tree is **not** permanent deletion from repository history. If the removed contact list contained real contact details, review GitHub visibility and history separately.

## Verified scope

Local checks execute the active Python modules and CLI entrypoints, 51 test methods (many with additional cases) and 149 code cells in the two revised notebooks. Historical files in `legacy/`, including the lab document and C++ source, are not tested or certified. The original lecture scripts are preserved as notes rather than silently presenting their old bugs as fixed.

The refactor and additional reference solutions are AI-assisted. Independently reproduce and understand the work before describing it as personal interview or portfolio experience.
