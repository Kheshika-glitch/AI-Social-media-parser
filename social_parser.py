from googleapiclient.discovery import build

API_KEY = "AIzaSyAAwXO03P7eOo-BfsFLg1GU5g783-2QS4I"

def get_video_id(url):
    # handles both long and short URLs
    if "watch?v=" in url:
        return url.split("v=")[1].split("&")[0]
    if "youtu.be/" in url:
        return url.split("youtu.be/")[1].split("?")[0]
    return None

def parse_social_link(url):
    video_id = get_video_id(url)

    if not video_id:
        return ["Invalid YouTube URL"]

    youtube = build("youtube", "v3", developerKey=API_KEY)

    comments = []

    request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        maxResults=50,
        textFormat="plainText"
    )

    response = request.execute()

    for item in response.get("items", []):
        text = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
        comments.append(text)

    return comments