# Memory Lab: When Should an Assistant Use a Remembered Fact?

A five-step teaching exercise about a common memory problem: a retrieved note can be relevant without being safe to use as a current answer.

## Predict, run, explain

A workshop used to keep spare microscope slides in Cabinet A. A newer note says Cabinet B. What should the assistant say if it can't verify that new note against the current inventory?

From this folder, run either command with Python 3.11 or newer:

```sh
python3 memory_demo.py
python3 -m unittest -v
```

On Windows, use `py -3` instead of `python3`. There are no packages to install, network calls, or credentials.

The CLI shows the same question and the same two notes twice. Only the fictional current note's verification flag changes:

| Current note | Expected answer |
|---|---|
| Verified against current inventory | Cabinet B, with evidence |
| Not verified | Defer and ask for a current inventory check |

The earlier note stays visible in both runs, but it is not evidence of where the slides are **now**. Read the five steps and explain why simply taking the newest retrieved text fails the second case. To run one condition separately, add `--case verified` or `--case unverified`.

## Reproducibility and limits

The two runs are independent and use immutable fictional notes. See [Verification](VERIFICATION.md) for the recorded test. To rerun, record `python3 --version` and compare your CLI output with the expected answers above.

The confirmation flag is fixture input, not a real validation service. Retrieval is simulated by supplying the same two known notes. This is a deterministic teaching example, not an LLM benchmark, production memory engine, or proof of permissions, audit, erasure, or operational performance.

## License
The original teaching example and documentation are provided under the [MIT License](LICENSE). The example uses fictional records only.
