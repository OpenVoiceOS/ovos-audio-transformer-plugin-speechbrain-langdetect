# Language selection
<!-- agent-hint
covers: how the plugin selects a language, the message context, and the limits
source: ovos_audio_transformer_plugin_speechbrain_langdetect/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: languages.md, python.md
-->

This page tells you how the plugin selects the language of a voice command. It also gives the limits that change the result.

## Steps

`ovos-dinkum-listener` 0.11.4a1 and later releases give the plugin the audio of the full command after the command ends, and before speech-to-text. Earlier releases, 0.5.0 included, give it only one microphone chunk, which the listener reads after the command ends. The result then does not describe the command. Do not use the plugin with these releases.

```mermaid
flowchart LR
    A[Command audio] --> B[Score each label of the model]
    B --> C[Keep your configured languages]
    C --> D[Select the highest score]
    D --> E[stt_lang and lang_probability]
    E --> F[Speech-to-text]
```

1. The plugin reads your languages: `lang` and `secondary_langs` in `mycroft.conf`.
2. The classifier gives a score to each of its labels. The plugin changes the scores to probabilities.
3. The plugin changes each label to a language tag.
4. It keeps the tags that have the same base language as one of your languages. For `en-GB`, the base language is `en`, and the plugin keeps `en-us`.
5. It divides each probability by the sum of the probabilities that stay.
6. It selects the tag with the highest value.

The plugin does not change the audio.

## Result

The plugin adds two values to the context of the message:

| Context key | Value |
| :--- | :--- |
| `stt_lang` | The selected language tag, in lowercase |
| `lang_probability` | The value of that tag, from 0 to 1 |

The log of the listener shows `Detected speech language '<tag>' with probability <value>`.

The listener gives a language to the speech-to-text plugin:

- When the base language of the result is the base language of `lang`, the listener uses your `lang` value.
- In all other cases, it uses the tag from the plugin. For example, a Portuguese result gives `pt-pt`, also when `secondary_langs` contains `pt-BR`.

The listener also writes the value that it uses to `stt_lang`.

## Limits

- **One configured language.** The plugin gives the listener an audio object as `stt_lang`. The listener raises `AttributeError` before speech-to-text runs, writes `voice_loop failed` to its log, and stops ([issue #33](https://github.com/OpenVoiceOS/ovos-audio-transformer-plugin-speechbrain-langdetect/issues/33)). Add a second language to `secondary_langs`, or remove the plugin.
- **A configured language that the model does not have.** The result is never that language. For example, the default model has no Danish. With `da-DK` as `lang` and `en-US` in `secondary_langs`, speech-to-text gets Danish speech as `en-us`. Do not use the plugin with such a language.
- **No configured language that the model has.** With two or more such languages, the plugin raises `ValueError`. The listener writes the error to its log, and sends the command to speech-to-text with no detected language.
- **No minimum value.** The plugin always selects one of your languages, also for speech in a different language.

## Order among audio transformers

The plugin is an audio transformer. Do not add it to the intent `pipeline` list.

The plugin sets its priority to 10, and no configuration key changes it. A transformer with a lower number runs first. An `order` list in the `audio_transformers` section replaces the priorities. A plugin that is not in the list does not run.

To keep the entry and not load the plugin, set `"active": false` in the entry.

---
[Home](index.md) · [Next →](languages.md)
