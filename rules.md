# Project Rules

1. **Vivado IPs and BDs are checked in as tcl scripts only.** Never commit generated outputs (including `.xci`). Use `write_bd_tcl -no_ip_version -force <path/bd_name.tcl>` for BDs and `write_ip_tcl -no_ip_version -force [get_ips <ip_name>] <path/ip_name.tcl>` for RTL IPs. Script names must match the BD/IP module name.

2. **`-no_ip_version` is used deliberately** to ease migration across Vivado versions. This is at some risk: some IPs only record user-modified parameters when writing a script, so a script may fail to fully reproduce a design. If that happens, fix parameters manually in the script rather than reverting to a generated output.

3. **Commit and rebuild often** when iterating on IPs/BDs, to catch script-reproduction issues early instead of letting them pile up.

4. **External vendor IPs go in `dev/ip_repos`**, added as a user IP repository. If multiple versions of an IP exist there, Vivado uses the highest version unless one is pinned explicitly.

5. **`dev/ip_cache` is not checked in.** It only caches generated IP outputs to speed up re-synthesis.

6. **Per-design build scripts are copies of `buildproj_runme.tcl`**, one per design/configuration, each setting its own project name, version, part, and top module before calling the shared `buildproj_lib_*.tcl` procedures. The project source lists (RTL files, IP and BD scripts, constraints, RDL outputs) in `proj_add_sources` (`buildproj_lib_vivado.tcl`) are per design and are edited for each design; avoid modifying the other shared library procedures for a single design's needs.

7. **Builds overwrite prior output with the same name and version.** Re-running `buildproj_runme.tcl` deletes/replaces any existing project under `dev/builds/vivado` and any archived outputs under `dev/builds/loads` for that project/version.

8. **Use `-tclargs nobuild` to create a project without running synth/impl/bitstream.** If the build is later run manually from the GUI instead, outputs are not archived to `dev/builds/loads`.

9. **RDL module files live in `dev/rdl/modules`, shared includes in `dev/rdl/includes`.** Edit `dev/rdl/fpga_top_address_map_documentation_csr/fpga_top_address_map_documentation_csr_rdl.rdl` only if full-chip documentation (html, markdown, docx, pdf) is needed; otherwise comment it out in `build_rdl.py`.

10. **Check `*_hwif.rpt` in `dev/rdl/generated`** after building RDL to confirm every hardware-interface signal is assigned in RTL.

11. **Generated RDL output in `dev/rdl/generated` is checked in** (cheader, docx, markdown, pdf, python, rtl, uvm and the plugin log), except `generated/html`, which is ignored through `dev/rdl/.gitignore` (the folder is deleted and rebuilt by `make rdl`, so the ignore rule cannot live inside it).


12. **Before changing any file, read its current contents first, and keep a copy of the old revision before applying changes.** Never edit blind or overwrite without a backup of what was there. For a git-tracked file, a committed state already serves as that backup; for anything else (uncommitted work, generated/scratch files), save a copy of the old version before modifying it.

13. **All rules for this project are stored in `rules.md` as a numbered list, except RTL/HDL coding rules, which are stored in `rules_hdl.md` as their own numbered list.** Do not put rules elsewhere (README.md, CLAUDE.md, comments, etc.) — add new ones to the matching file, keep each file's numbering sequential.

14. **Every conflict, open question, pending decision, or missing piece of information is tracked in `openitems.md`**, numbered sequentially as `OI.<group>.<item>` (e.g. `OI.1.1`). When an item is resolved, delete its entry entirely — do not just mark it done.

15. **Before executing a compile (synth/impl/bitstream build), ask the user to confirm `openitems.md` has no remaining open items.** Do not launch a build while open items are outstanding without explicit user confirmation to proceed anyway.

16. **Always re-read a file right before changing it, never rely on an earlier in-conversation read.** The user may edit files directly outside the AI interface (IDE, other tools) between turns; a stale in-context copy can silently overwrite those edits. This is in addition to rule 12 — re-read for freshness even if the file was already read earlier in the session.

17. **Save the current state to `current_state.md` whenever the interface has been idle for 15 minutes.** Do not wait for the next significant action: record the status, in-progress work, and notes for the next session so nothing is lost if the session ends or the context resets. Following rule 16, re-read `current_state.md` before updating it.

18. **Use as few Bash commands as possible.** Prefer the dedicated Read, Edit, Write and search tools for reading, changing and finding files. Use Bash only when no dedicated tool can do the job, and combine related steps into one command instead of running many small ones.

19. **IP-XACT is not used.** Do not install or use PeakRDL-ipxact (the `ip-xact` importer/exporter) or PeakRDL-systemrdl, and do not install the `peakrdl` meta-package, which pulls both in. Install `peakrdl-cli` plus each exporter that is needed (see `dev/tools/peakrdl/install_peakrdl.py`).

20. **Never assume — always ask.** When anything is unclear, ambiguous or not specified (intent, scope, names, paths, values, versions, behaviour, which option to pick), ask the user before acting instead of choosing a default. This includes details that go beyond what was literally asked. If the question cannot be answered right away, record it in `openitems.md` (rule 14) and do not act on a guess.

21. **Intermediate files not related to project files are never added to git.** Tool logs, session folders, scratch outputs and similar intermediates (e.g. `.vivado-ai/` from the Vivado MCP) go into `.gitignore` instead.

22. **Files that are no longer used are moved to `archive/` in the project root, never deleted.** `archive/` is in `.gitignore` (not in git), so the move shows in git as a removal. Files in `archive/` are not part of any build (not imported in the Vivado scripts). Applies to project files, not to generated or scratch intermediates (rule 21).

23. **Git identity: use the project identity only for the commit, restore the original before the push.** Before every `git commit` (also `--amend`, rebase and history rewrites), set the repo-local identity: `git config --local user.name "wolfy-42"` and `git config --local user.email "wolfy-42"`. Right after the commit, and in any case before every `git push`, restore the original by removing the local override (`git config --local --unset user.name` and `git config --local --unset user.email`), so the global git identity applies again; the push is done with the original identity. Only the repo-local config is changed, never the global one, and the file header `Author` lines stay `wolfy-42`. Never write the original name or email into a project file.

24. **Use a sub-agent for any task expected to take longer than about 10 seconds.** Hand it the goal, the files to look at and the constraints (these rules apply to its work too); the main session keeps the conversation with the user, makes no decision on the user's behalf and reports the sub-agent's result. Only actions that take less than about 10 seconds are done directly in the main session.
