import requests
import json
import time
from typing import List, Dict, Any
from italian_sentiment import SentimentAnalyzer

limit = 0
analyzer = SentimentAnalyzer()

def get_facebook_post_comment(post_id: str, access_token: str, limit: int = 100) -> List[Dict[str, Any]]:
    """
    Docstring for get_facebook_post_comment
    
    :param post_id: Description
    :type post_id: str
    :param access_token: Description
    :type access_token: str
    :param limit: Description
    :type limit: int
    :return: Description
    :rtype: List[Dict[str, Any]]
    """
    url = f"https://graph.facebook.com/v20.0/{post_id}/comments"
    params = {
        'access_token': access_token,
        'fields': 'message,created_time,from{name,id},like_count',
        'limit': limit
    }
    comments = []
    has_next = True
    while has_next and limit >= 2:
        response = requests.get(url, params=params)
        data = response.json()
        if 'data' in data:
            comments.extend(data['data'])
            if 'paging' in data and 'next' in data['paging']:
                url = data['paging']['next']
                params = {}  # Usa solo per next page
            else:
                has_next = False
        else:
            print(f"Errore: {data}")
            break
        time.sleep(1)  # Rate limiting
    return comments

def get_facebook_page_posts(access_token: str, limit: int = 100) -> List[Dict[str, Any]]:
    """
    Recupera i post di una Facebook Page inclusi i commenti.
    Richiede Page Access Token con permessi: pages_read_engagement, pages_manage_engagement.
    """
    url = f"https://graph.facebook.com/v20.0/me/feed"
    params = {
        'access_token': access_token,
        'fields': 'id,message,created_time,comments{message,created_time,from{name,id},like_count}',
        'limit': limit
    }
    posts = []
    has_next = True
    while has_next and limit >= 2:
        response = requests.get(url, params=params)
        data = response.json()
        if 'data' in data:
            posts.extend(data['data'])
            if 'paging' in data and 'next' in data['paging']:
                url = data['paging']['next']
                params = {}  # Usa solo per next page
            else:
                has_next = False
        else:
            print(f"Errore: {data}")
            break
        time.sleep(1)  # Rate limiting
    return posts

def save_to_json(posts: List[Dict[str, Any]], filename: str = "facebook_posts.json"):
    """Salva i dati in JSON."""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(posts, f, ensure_ascii=False, indent=2)
    print(f"Dati salvati in {filename}")

# Esempio d'uso
if __name__ == "__main__":
    ACCESS_TOKEN = "....."  # Genera da Graph API Explorer
    
    posts = get_facebook_page_posts(ACCESS_TOKEN)

    #prendi l'id di un post e prendi i commenti di quel post
    post_id = posts[0]['id']

    print(f"ID del primo post: {post_id}")
    comments = get_facebook_post_comment(post_id, ACCESS_TOKEN)
    print(f"Recuperati {len(comments)} commenti per il post {post_id}.")
    save_to_json(comments, filename="facebook_post_comments.json")

    print(f"Recuperati {len(posts)} post.")
    save_to_json(posts)

    sentiment = analyzer.predict_sentiment([comments[0]['message']])
    print(f"Sentiment del primo commento: {sentiment[0]}")

   