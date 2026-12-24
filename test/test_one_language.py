"""The detector with one configured language. No test loads a model."""
from unittest.mock import patch

import pytest

import ovos_audio_transformer_plugin_speechbrain_langdetect as plugin

AUDIO = b"\0\0" * 16000


@pytest.fixture
def detector():
    with patch.object(plugin.EncoderClassifier, "from_hparams"):
        detector = plugin.SpeechBrainLangClassifier()
    with patch.object(detector, "signal2probs",
                      return_value={"en-us": 0.6, "es-es": 0.2, "fr-fr": 0.2}):
        yield detector


@pytest.mark.parametrize("languages, language, probability", [
    ({"en-US", "es-ES"}, "en-us", 0.75),
    ({"pt-PT"}, "pt-PT", 1.0),
])
def test_the_context_of_the_listener(detector, languages, language, probability):
    with patch.object(plugin, "get_valid_languages", return_value=languages):
        audio, context = detector.transform(AUDIO)
    assert audio == AUDIO
    assert context == {"stt_lang": language,
                       "lang_probability": pytest.approx(probability)}


def test_the_languages_of_the_caller(detector):
    assert detector.detect(AUDIO, valid_langs=["es-ES"]) == ("es-ES", 1.0)
