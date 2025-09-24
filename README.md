# YouTube to Google Sheets

This is a simple web application that allows you to search for YouTube videos based on a keyword and populate a Google Sheet with the results.

## Setup

1.  **Install Dependencies:**
    ```
    pip install -r requirements.txt
    ```

2.  **Create Google Cloud Project and Enable APIs:**
    *   Create a new project in the [Google Cloud Console](https://console.cloud.google.com/).
    *   Enable the **YouTube Data API v3** and the **Google Sheets API**.

3.  **Create a Service Account:**
    *   In the Google Cloud Console, navigate to **IAM & Admin > Service Accounts**.
    *   Click **Create Service Account**.
    *   Give the service account a name and description, then click **Create and Continue**.
    *   Grant the service account the **Editor** role, then click **Continue**.
    *   Click **Done**.
    *   Find the service account you just created in the list, click the three dots under **Actions**, and select **Manage keys**.
    *   Click **Add Key > Create new key**.
    *   Select **JSON** as the key type and click **Create**.
    *   A JSON file will be downloaded. Rename it to `service_account.json` and place it in the root of this project.

4.  **Share the Google Sheet:**
    *   Open the Google Sheet you want to use.
    *   Click the **Share** button in the top right corner.
    *   Share the sheet with the service account's email address (you can find this in the `service_account.json` file). Give it **Editor** permissions.

5.  **Get a YouTube API Key:**
    *   In the Google Cloud Console, navigate to **APIs & Services > Credentials**.
    *   Click **Create Credentials > API key**.
    *   Copy the API key.

## Running the Application

1.  **Run the Flask App:**
    ```
    python app.py
    ```

2.  **Open the Application in your Browser:**
    *   Navigate to `http://127.0.0.1:5000`.
    *   Fill in the form with your keyword, YouTube API key, and the ID of your Google Sheet.
    *   Click **Search and Populate Sheet**.

### Finding your Google Sheet ID

The Google Sheet ID is the long string of characters in the URL of your sheet. For example, in the URL `https://docs.google.com/spreadsheets/d/12345abcdefg/edit`, the Sheet ID is `12345abcdefg`.
