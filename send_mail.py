import smtplib
from email.mime.text import MIMEText

def send_mail():
    mail_from = "" # 送り主　基本的には自分で良い。
    mail_to = ""　# 送り先
    
    msg = MIMEText("テストです", "plain", "utf-8") # メッセージ内容
    msg['Subject'] = "システムチェック"
    msg['From'] = mail_from
    msg['To'] = mail_to

    try:
        with smtplib.SMTP('', 25) as server: # SMTPの入力
            server.send_message(msg)
        print("送信完了")
    except Exception as e:
        print(f"失敗: {e}")

if __name__ == "__main__":
    send_mail()
