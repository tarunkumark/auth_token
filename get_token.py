from flask import Flask, redirect, request, jsonify, session, url_for
from google_auth_oauthlib.flow import Flow
import os

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "your_secret_key")  # Use a secure key
app.config["PREFERRED_URL_SCHEME"] = "https"
# OAuth 2.0 Scopes
SCOPES = [
    "https://www.googleapis.com/auth/calendar",
    "https://www.googleapis.com/auth/calendar.readonly",
    "https://www.googleapis.com/auth/calendar.calendars",
    "https://www.googleapis.com/auth/calendar.calendars.readonly",
    "https://www.googleapis.com/auth/calendar.events",
    "https://www.googleapis.com/auth/calendar.events.owned",
    "https://www.googleapis.com/auth/calendar.events.owned.readonly",
    "https://www.googleapis.com/auth/calendar.events.readonly",
    "https://www.googleapis.com/auth/calendar.calendarlist",
    "https://www.googleapis.com/auth/calendar.calendarlist.readonly",
    "https://www.googleapis.com/auth/calendar.app.created",
    "https://www.googleapis.com/auth/calendar.events.public.readonly",
    "https://www.googleapis.com/auth/userinfo.email",
    "https://www.googleapis.com/auth/userinfo.profile",
    "openid",
]

# client_id='8637139449-s6ejaphl1tj37930of92d262o33br536.apps.googleusercontent.com'

# Client Config Dictionary
import json

CLIENT_CONFIG = {}
    # CLIENT_CONFIG = {
    #     "web": {
    #         "client_id": "1013701545344-75cikrf6pcfatnkgslg413jiks392u55.apps.googleusercontent.com",
    #         "project_id": "sodium-chalice-367313",
    #         "auth_uri": "https://accounts.google.com/o/oauth2/auth",
    #         "token_uri": "https://oauth2.googleapis.com/token",
    #         "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
    #         "client_secret": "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",
    #         "redirect_uris": [
    #             "https://salesagent-1092345142956.us-central1.run.app/api/auth/callback/google",
    #             "https://salesagent-1092345142956.us-central1.run.app/api/auth/callback/google/",
    #             "https://salessam-dev.deepweaver.ai/api/auth/callback/google/",
    #             "https://salessam-dev.deepweaver.ai/api/auth/callback/google",
    #             "https://oda-fec11a05df944e51b79882745c5ab7f7-da5.data.digitalassistant.oci.oraclecloud.com/botsui/connectors/v2/callback",
    #             "https://oda-fec11a05df944e51b79882745c5ab7f7-da5.data.digitalassistant.oci.oraclecloud.com/connectors/v2/callback",
    #             "https://auth-token-m5dv.onrender.com",
    #             "https://auth-token-m5dv.onrender.com/callback/",
    #             "https://auth-token-m5dv.onrender.com/callback",
    #             "https://auth-token-m5dv.onrender.com/auth/",
    #             "http://localhost:5000/callback",
    #             "https://auth-token-98088359769.us-central1.run.app/callback"
    #         ],
    #         "javascript_origins": [
    #             "http://localhost",
    #             "https://salesagent-be-1092345142956.us-central1.run.app",
    #             "https://salesagent-1092345142956.us-central1.run.app",
    #             "https://salessam-dev.deepweaver.ai",
    #             "https://oda-fec11a05df944e51b79882745c5ab7f7-da5.data.digitalassistant.oci.oraclecloud.com",
    #             "https://auth-token-m5dv.onrender.com",
    #             "https://auth-token-98088359769.us-central1.run.app"
    #         ],
    #     }
    # }
with open("client_secret_8637139449-s6ejaphl1tj37930of92d262o33br536.apps.googleusercontent.com.json", "r") as file:
    CLIENT_CONFIG = json.load(file)

@app.route("/auth")
def auth():
    """Initiates Google OAuth authentication and redirects the user"""
    flow = Flow.from_client_config(CLIENT_CONFIG, scopes=SCOPES)
    
    # Explicitly set HTTPS redirect URI
    flow.redirect_uri = url_for("callback", _external=True)

    auth_url, state = flow.authorization_url(
        access_type="offline", include_granted_scopes="true"
    )
    session["state"] = state  # Store state in session for validation
    return redirect(auth_url)


@app.route("/callback")
def callback():
    """Handles OAuth callback and retrieves the access token"""
    if "state" not in session or request.args.get("state") != session["state"]:
        return jsonify({"error": "Invalid state parameter"}), 400

    flow = Flow.from_client_config(CLIENT_CONFIG, scopes=SCOPES)
    flow.redirect_uri = url_for("callback", _external=True)

    flow.fetch_token(authorization_response=request.url)

    creds = flow.credentials
    return jsonify({"access_token": creds.token})


if __name__ == "__main__":
    from werkzeug.middleware.proxy_fix import ProxyFix

    app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)
    app.run(host="0.0.0.0", port=5000)
