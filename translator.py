
import requests

def translate_text(text, source_lang, target_lang):

    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source_lang}|{target_lang}"
    }

    try:
        response = requests.get(url, params=params, timeout=15)

        response.raise_for_status()

        data = response.json()

        if data.get("responseStatus") != 200:
            raise Exception(data.get("responseDetails", "Translation failed"))

        if data.get("quotaFinished"):
            raise Exception("Daily translation limit reached.")

        translated_text = data["responseData"]["translatedText"]

        return translated_text

    except requests.exceptions.RequestException as e:
        raise Exception(f"API connection error: {e}")
