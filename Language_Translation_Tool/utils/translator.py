from deep_translator import GoogleTranslator

def translate_text(text, source, target):
    translated = GoogleTranslator(
        source=source.lower(),
        target=target.lower()
    ).translate(text)

    return translated