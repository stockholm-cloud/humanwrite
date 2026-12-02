# HumanWrite development

Read PROJECT.md and MASTER_PROMPT.md before making architectural changes. Keep the installable skill self-contained in skills/humanwrite. Preserve independent RU and EN guidance and mixed-language support. Place research, test fixtures and tools outside the runtime. Use original examples and record upstream provenance before reuse.

Run `python -m unittest discover -s tests -v` in the development environment described in docs/development.md before reporting structural changes as verified. Record actual checks and open questions in docs/STATUS.md. Follow MASTER_PROMPT.md for model evaluation and authorization of substantial model usage.
