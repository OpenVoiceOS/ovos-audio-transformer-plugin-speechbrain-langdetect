# SpeechBrain Lang Detect
<!-- agent-hint
covers: what the plugin does, install, configuration and one Python example
source: ovos_audio_transformer_plugin_speechbrain_langdetect/__init__.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) audio transformer plugin detects the spoken language of a voice command before speech-to-text. It uses a [SpeechBrain](https://speechbrain.github.io/) classifier, and it selects one of the languages in your configuration.

## Install

```bash
uv pip install --prerelease=allow "ovos-dinkum-listener>=0.11.4a1" ovos-audio-transformer-plugin-speechbrain-langdetect
```

Run this in the environment that runs the listener, then restart the listener. The install includes PyTorch, which SpeechBrain requires. The first start needs a network connection to get the model.

The command allows prereleases because only a prerelease of `ovos-dinkum-listener` gives the audio of the full command to the plugin.

## Configuration

Add the plugin to the `audio_transformers` section of `mycroft.conf`. Set `secondary_langs` to the other languages that you speak.

```json
{
  "secondary_langs": ["es-ES"],
  "audio_transformers": {
    "ovos-audio-transformer-plugin-speechbrain-langdetect": {}
  }
}
```

| Key | Default | Effect |
| :--- | :--- | :--- |
| `model` | `speechbrain/lang-id-commonlanguage_ecapa` | The SpeechBrain classifier to load. Before you change it, read [Languages and models](docs/languages.md#models). |
| `use_cuda` | `false` | `true` loads the classifier on a CUDA GPU. |

With a listener, the plugin needs `ovos-dinkum-listener` 0.11.4a1 or a later release, which loads it from the section above. Earlier releases, 0.5.0 included, give the plugin only one microphone chunk from after the command. The plugin then cannot detect the language of the command.

**The plugin needs two or more languages.** With one configured language it gives the listener a wrong value, and the listener service stops with an error at the first command ([issue #33](https://github.com/OpenVoiceOS/ovos-audio-transformer-plugin-speechbrain-langdetect/issues/33)). Add a second language to `secondary_langs`, or remove the plugin from your configuration.

## Example

```python
from ovos_plugin_manager.utils.audio import AudioData

from ovos_audio_transformer_plugin_speechbrain_langdetect import SpeechBrainLangClassifier

audio = AudioData.from_file("command.wav")  # a 16000 Hz recording
detector = SpeechBrainLangClassifier()
lang, prob = detector.detect(audio, valid_langs=["en-US", "es-ES"])
print(lang, prob)
```

The result is a lowercase language tag, `en-us` or `es-es`, and a number from 0 to 1.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Language selection](docs/detection.md) | The steps from the audio to the language, and the limits |
| [Languages and models](docs/languages.md) | The languages that the plugin can return, and the models that work |
| [Use from Python](docs/python.md) | The `detect` method, its input and its result, and the STT server |
| [Audio transformers](https://openvoiceos.github.io/beta-technical-manual/audio-transformers/) | How audio transformers work in OpenVoiceOS |

## Related projects

- [ovos-audio-transformer-plugin-bandpass](https://github.com/OpenVoiceOS/ovos-audio-transformer-plugin-bandpass) - band-pass filter audio transformer for OpenVoiceOS
- [ovos-audio-transformer-plugin-ggwave](https://github.com/OpenVoiceOS/ovos-audio-transformer-plugin-ggwave) - data-over-sound audio transformer for OpenVoiceOS

## License

Apache-2.0
