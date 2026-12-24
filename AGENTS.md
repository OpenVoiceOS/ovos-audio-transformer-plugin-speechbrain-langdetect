# AGENTS.md

OpenVoiceOS audio transformer plugin that detects the spoken language of a voice command with a SpeechBrain classifier. The entry point group is `opm.transformer.audio`.

## Map

| Path | Content |
| :--- | :--- |
| `ovos_audio_transformer_plugin_speechbrain_langdetect/__init__.py` | `SpeechBrainLangClassifier`: model load, label to tag table, `detect` |
| `ovos_audio_transformer_plugin_speechbrain_langdetect/version.py` | Version block. The release workflows write it. Do not edit it |
| `pyproject.toml` | Package data, dependencies, entry point |
| `docs/` | User documentation. `docs/check_examples.py` compares it with the source |
| `.github/workflows/` | CI. Most jobs call the reusable workflows of `OpenVoiceOS/gh-automations` |

`transform` and the `stt_lang` context come from `AudioLanguageDetector` in `ovos-plugin-manager` (`templates/transformers.py`).

## Commands

The repository has no tests.

```bash
ruff check . --exclude _gh_automations   # lint.yml
uv build                                 # build-tests.yml
python3 docs/check_examples.py           # docs against the source; no CI job runs it
```

## Rules that CI checks

- `build-tests.yml`: the package builds and installs.
- `opm-check.yml`: OPM finds the plugin.
- `license_check.yml`: licenses of the dependencies. The file lists the excluded packages.
- `pip_audit.yml`: known vulnerabilities in the dependencies.
- `repo-health.yml`: required files, and the `START_VERSION_BLOCK` and `END_VERSION_BLOCK` markers in `version.py`.
- `release_workflow.yml`: a merged pull request into `dev` publishes an alpha release. A pull request that changes only documentation publishes none. `docs/check_examples.py` does not count as documentation.

## Rules for changes

- A change to the label table or to a configuration key also changes `docs/languages.md` or the README key table. `docs/check_examples.py` fails when they differ.
- Use a conventional commit title. `conventional-label.yaml` labels the pull request from the title.
