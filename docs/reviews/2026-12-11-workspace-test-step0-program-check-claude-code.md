# Check of the workspace removal test's step 0 program (2026-12-11)

*An independent read by a separate reviewing agent of `src/step0_collect.py`, `src/step0_analyse.py`,
`src/step0_launch.sh`, `src/step0_watch.sh` and their tests, against design 0.7.2 (sections 4 to 6 and 9), the item
authoring specification (sections 10, 11 and 18) and the go request. It ran the tests and the whole collection on
tiny stand-ins, contacted no vendor and edited nothing. Recorded here in short, with what was done about each.*

**Verdict as given:** close, with three findings blocking the launch; fit to launch once they are fixed.

1. **Blocking, fixed: the chat lens check read at the wrong position for 116 of 403 prompts.** The chat templates
   trim trailing spaces, so the prompt's place in the rendering was not found. The search now uses the trimmed prompt,
   and the run stops with an error if a prompt is still not found.
2. **Blocking, fixed: if SSH never worked, the pod would bill until the ceiling.** The connection, the copy and the
   start are each checked, and the pod is deleted if any fails.
3. **Blocking, fixed: an unreadable creation output left a pod with no laptop deadline.** The creation time is now read
   before the call, error text is kept apart, the output is read leniently, and if no id comes back the pod is found by
   its run name and deleted. The flags were checked against the real tool's help.
4. **Fixed: line length's lens check read the wrong tens word for 14 of 40 passages.** All eight tens words are now
   recorded, and the value is taken from the length itself.
5. **Fixed: Comparison 1 could have blown the time.** It now uses a batched Cholesky solve, and the run checks the
   quick try's time per question before starting the full run, stopping if the projection would not fit.
6. **Fixed: the lens-quality file kept only averages.** Every hit is saved, per prompt, per layer and per word, with
   the target field, and the reading of "target word" is fixed in the go request's addendum before the run.
7. **Fixed: the watcher could not tell a dead run.** A log unchanged for 45 minutes counts as finished.
8. **Fixed: the ranking was done in 16-bit numbers.** The lens directions are now kept in 32-bit, with 32-bit products.
9. **Fixed: the analysis missed two stops** (over the ceiling, and a failed identity check).
10. **Noted: the Mac must stay awake.** The timers now run under the stronger keep-awake setting, and John is asked to
    keep the lid open during the run.
11. **Fixed: missing padding would have given a silently wrong reading.** The run now stops if the padding is empty.
12. **Fixed before the run: the local-cue measure.** Its reading is fixed in the go request's addendum, with the other
    reading reported beside it.
