import requests
import json

def emotion_detector(text_to_analyze):
    """
    Function to run emotion detection using the Watson NLP library.
    """
    # URL for the Watson NLP Emotion Predict service
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    
    # Headers required by the Watson NLP service
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    
    # The input JSON payload
    myobj = { "raw_document": { "text": text_to_analyze } }
    
    # Make the POST request
    response = requests.post(url, json=myobj, headers=headers)
    
    # Check if the response is successful (200 OK)
    if response.status_code == 200:
        # Parse the JSON response
        formatted_response = json.loads(response.text)
        
        # Extract the emotions dictionary from the response structure
        emotions = formatted_response['emotionPredictions'][0]['emotion']
        
        # Find the emotion with the highest score
        dominant_emotion = max(emotions, key=emotions.get)
        
        # Add the dominant emotion to the dictionary
        emotions['dominant_emotion'] = dominant_emotion
        
        return emotions
    else:
        # Handle error cases (e.g., status code 400 for blank input)
        return None