# Languages and models
<!-- agent-hint
covers: the labels that the plugin maps to language tags, and the models that work
source: ovos_audio_transformer_plugin_speechbrain_langdetect/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: detection.md, python.md
-->

This page lists the languages that the plugin can return. It also tells you which models work.

## Models

The default model is [speechbrain/lang-id-commonlanguage_ecapa](https://huggingface.co/speechbrain/lang-id-commonlanguage_ecapa). Set the `model` key to load a different one.

The plugin changes each label of the model to a language tag with a fixed table of 45 labels. It reads the text before a `:` in a label. A model works only when the table contains all its labels. For any other label, each detection raises `KeyError`. The listener then writes the error to its log, and uses no detected language.

- A VoxLingua107 model for 107 languages has more labels than the table, so it does not work.
- A model with a Hindi label does not work, because the table has no Hindi.

SpeechBrain gets the model from the source that `model` names. It saves the model files, or links to them, in `speechbrain` in `$XDG_DATA_HOME`. By default, this is `~/.local/share/speechbrain`. All models use this directory. When it contains a model, SpeechBrain loads those files and ignores `model`. Before you change `model`, move or delete the directory.

## Languages

The plugin matches the base language only. The region in your configuration does not change the returned tag.

| Your language | Model label | Returned tag |
| :--- | :--- | :--- |
| `pt-PT` | `Portuguese` | `pt-pt` |
| `pt-BR` | `Portuguese` | `pt-pt` |
| `es-CO` | `Spanish` | `es-es` |
| `fr-FR` | `French` | `fr-fr` |
| `it-IT` | `Italian` | `it-it` |
| `de-DE` | `German` | `de-de` |
| `nl-NL` | `Dutch` | `nl-nl` |
| `da-DK` | not supported | none |
| `kab` | `Kabyle` | `kab-dz` |
| `hi-IN` | not supported | none |
| `bn-IN` | not supported | none |
| `mwr` | not supported | none |

## Other languages

| Model label | Returned tag |
| :--- | :--- |
| `Arabic` | `ar-sa` |
| `Breton` | `br-fr` |
| `Catalan` | `ca-es` |
| `Hakha_Chin` | `cnh` |
| `Czech` | `cs-cz` |
| `Chuvash` | `cv-ru` |
| `Welsh` | `cy-gb` |
| `Dhivehi` | `dv-mv` |
| `Greek` | `el-gr` |
| `English` | `en-us` |
| `Esperanto` | `eo` |
| `Estonian` | `et-ee` |
| `Basque` | `eu-es` |
| `Persian` | `fa-ir` |
| `Frisian` | `fy-nl` |
| `Interlingua` | `ia` |
| `Indonesian` | `id-id` |
| `Japanese` | `ja-jp` |
| `Georgian` | `ka-ge` |
| `Kyrgyz` | `ky-kg` |
| `Latvian` | `lv-lv` |
| `Mongolian` | `mn-mn` |
| `Maltese` | `mt-mt` |
| `Polish` | `pl-pl` |
| `Romansh_Sursilvan` | `rm-sursilvan` |
| `Romanian` | `ro-ro` |
| `Russian` | `ru-ru` |
| `Kinyarwanda` | `rw-rw` |
| `Sakha` | `sah-ru` |
| `Slovenian` | `sl-si` |
| `Swedish` | `sv-se` |
| `Tamil` | `ta-in` |
| `Turkish` | `tr-tr` |
| `Tatar` | `tt-ru` |
| `Ukrainian` | `uk-ua` |
| `Chinese_China` | `zh-cn` |
| `Chinese_Hongkong` | `zh-hk` |
| `Chinese_Taiwan` | `zh-tw` |

---
[← Prev](detection.md) · [Home](index.md) · [Next →](python.md)
