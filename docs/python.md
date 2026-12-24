# Use from Python
<!-- agent-hint
covers: the class, the detect method, its input and result, and the STT server option
source: ovos_audio_transformer_plugin_speechbrain_langdetect/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: detection.md, languages.md
-->

This page is for a program that detects the language of audio without a listener.

## Load the classifier

`SpeechBrainLangClassifier(config=None)` loads the model. Give the keys `model` and `use_cuda` in `config`:

```python
from ovos_audio_transformer_plugin_speechbrain_langdetect import SpeechBrainLangClassifier

detector = SpeechBrainLangClassifier(config={"use_cuda": True})
```

With no `config`, or with an empty one, the class reads `audio_transformers.ovos-audio-transformer-plugin-speechbrain-langdetect` in `mycroft.conf`.

## Detect a language

`detect(audio_data, valid_langs=None)` takes two arguments:

- `audio_data` is an `AudioData` object, or raw bytes. The plugin reads raw bytes as 16-bit mono audio at 16000 Hz. It does not resample, so give it audio at 16000 Hz.
- `valid_langs` is a list of language tags. With no list, the plugin uses `lang` and `secondary_langs` from `mycroft.conf`.

The method returns a tuple of the language tag and its probability. With one valid language it runs no classification, and returns the audio object and an empty dictionary. Test the number of languages before you call the method. When the model has none of the valid languages, the method raises `ValueError`.

The [README](../README.md#example) has a full example.

## With the STT server

`ovos-stt-server` from [ovos-stt-http-server](https://github.com/OpenVoiceOS/ovos-stt-http-server) takes the plugin name in its `--lang-engine` option. Use a prerelease of the server: its release 0.1.4 requires an `ovos-plugin-manager` that this plugin does not accept.

```bash
uv pip install --prerelease=allow ovos-stt-http-server ovos-audio-transformer-plugin-speechbrain-langdetect
ovos-stt-server --engine <stt plugin> --lang-engine ovos-audio-transformer-plugin-speechbrain-langdetect
```

`POST /lang_detect` takes raw audio and an optional `valid_langs` list, separated by commas. It returns `lang` and `conf`. When `mycroft.conf` has only one language, send `valid_langs` with the request.

---
[← Prev](languages.md) · [Home](index.md)
