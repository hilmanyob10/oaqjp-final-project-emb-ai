"""Emotion detection using the Watson NLP library."""
import json

import requests

URL = (
    "https://sn-watson-emotion.labs.skills.network/v1/"
    "watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
HEADERS = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
EMOTIONS = ("anger", "disgust", "fear", "joy", "sadness")


def emotion_detector(text_to_analyse):
    """Return the score of each emotion and the dominant emotion.

    All values are None when the server answers with status code 400 (blank input).
    """
    input_json = {"raw_document": {"text": text_to_analyse}}
    response = requests.post(URL, json=input_json, headers=HEADERS, timeout=10)

    if response.status_code == 400:
        result = {emotion: None for emotion in EMOTIONS}
        result["dominant_emotion"] = None
        return result

    formatted_response = json.loads(response.text)
    scores = formatted_response["emotionPredictions"][0]["emotion"]

    result = {emotion: scores[emotion] for emotion in EMOTIONS}
    result["dominant_emotion"] = max(EMOTIONS, key=scores.get)
    return result
