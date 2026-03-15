import os
import requests
from dotenv import load_dotenv

# .envファイルから環境変数を読み込む
load_dotenv()

# 1. 取得したAPIキーとVoice ID（ご自身の声）を設定します
API_KEY = os.getenv("API_KEY")
VOICE_ID = os.getenv("VOICE_ID")

# 2. 読み上げたい台本（DX研修の導入部分）
# ※ここに直接テキストを打ち込むか、テキストファイルを読み込ませることも可能です。
text_data = "皆さん、お疲れ様です。本日のDX・業務改善研修へようこそ。早速ですが、皆さんの部署では毎月の手作業でのデータ入力に時間を奪われていませんか？"

# 3. Fish Audio APIのエンドポイントと通信設定
url = "https://api.fish.audio/v1/tts"
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
    "model": "s2-pro"
}

# 4. 送信するデータ（JSON形式）
# ※Fish Audioの最新仕様に合わせてパラメータ名(reference_id等)は適宜調整してください。
payload = {
    "text": text_data,
    "reference_id": VOICE_ID,
    "format": "mp3" # 音声ファイルの形式を指定
}

# 5. APIへリクエストを送信
print("ご自身の声で音声を生成中です...")
response = requests.post(url, headers=headers, json=payload)

# 6. 結果の受け取りと保存
if response.status_code == 200:
    # 成功した場合、音声ファイルとして保存
    with open("dx_training_intro.mp3", "wb") as f:
        f.write(response.content)
    print("音声の生成が完了しました！ 'dx_training_intro.mp3' を再生して確認してください。")
else:
    # 失敗した場合、エラー内容を表示
    print(f"エラーが発生しました (ステータスコード: {response.status_code})")
    print(response.text)