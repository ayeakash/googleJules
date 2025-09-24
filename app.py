from flask import Flask, render_template, request, redirect, url_for, flash
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key'  # Replace with a real secret key

SCOPES = ['https://www.googleapis.com/auth/spreadsheets']
SERVICE_ACCOUNT_FILE = 'service_account.json'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    keyword = request.form['keyword']
    api_key = request.form['api_key']
    sheet_id = request.form['sheet_id']

    try:
        youtube = build('youtube', 'v3', developerKey=api_key)
        search_request = youtube.search().list(
            q=keyword,
            part='snippet',
            maxResults=10,
            type='video'
        )
        search_response = search_request.execute()

        video_ids = [item['id']['videoId'] for item in search_response['items']]

        video_request = youtube.videos().list(
            part="snippet,statistics",
            id=','.join(video_ids)
        )
        video_response = video_request.execute()

        videos = []
        for item in video_response['items']:
            videos.append({
                'title': item['snippet']['title'],
                'upload_date': item['snippet']['publishedAt'],
                'views': item['statistics']['viewCount'],
                'comments': item['statistics'].get('commentCount', 0)
            })

        # Google Sheets API call
        try:
            creds = service_account.Credentials.from_service_account_file(
                SERVICE_ACCOUNT_FILE, scopes=SCOPES)
            service = build('sheets', 'v4', credentials=creds)
            sheet = service.spreadsheets()

            # Clear the sheet before writing new data
            sheet.values().clear(spreadsheetId=sheet_id, range='A1:D').execute()

            # Write headers
            sheet.values().update(
                spreadsheetId=sheet_id,
                range='A1',
                valueInputOption='RAW',
                body={'values': [['Title', 'Upload Date', 'Views', 'Comments']]}
            ).execute()

            # Write video data
            rows = []
            for video in videos:
                rows.append([video['title'], video['upload_date'], video['views'], video['comments']])

            sheet.values().update(
                spreadsheetId=sheet_id,
                range=f'A2',
                valueInputOption='RAW',
                body={'values': rows}
            ).execute()

            flash("Sheet updated successfully!")
            return redirect(url_for('index'))

        except FileNotFoundError:
            flash("The service_account.json file was not found. Please make sure it is in the correct location.")
            return redirect(url_for('index'))
        except HttpError as e:
            flash(f"An error occurred with the Google Sheets API: {e.content}")
            return redirect(url_for('index'))

    except HttpError as e:
        flash(f"An error occurred with the YouTube API: {e.content}")
        return redirect(url_for('index'))
    except Exception as e:
        flash(f"An unexpected error occurred: {e}")
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
