import os
import ollama
from twilio.rest import Client

account_sid = os.getenv('ACCOUNT_SID')
auth_token = os.getenv('AUTH_TOKEN')
client = Client(account_sid, auth_token)

def send_watsapp_msgs(recipitent_num,message_content):
    try:
        message = client.messages.create(
        from_ = 'whatsapp:+14155238886',
        body = message_content,
        to = f'whatsapp:{recipitent_num}'
        )
        print(f"Message Succesfully Sent. Message SID {message.sid}")
    except Exception as e:
        print(e)
recipitent_number = str(input("Enter Phone Number With Country Code: "))
message_content = str(input("Enter Message: "))
send_watsapp_msgs(recipitent_number,message_content)
# message = client.messages.create(
#   from_='whatsapp:+923296125762',
#   content_sid='HXb5b62575e6e4ff6129ad7c8efe1f983e',
#   content_variables='{"1":"12/1","2":"3pm"}',
#   to='whatsapp:+923227426773'
# )

# print(message_content.sid)