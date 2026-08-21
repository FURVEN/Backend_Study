process_name="SAP Invoice"
bot_name="BOT01"
duration=32
is_success=True
error_message=None

if error_message==None:
    print(bot_name+"에서 "+process_name+"가 실행되었으며 실행시간은 "+str(duration)+"입니다.")
else :
    print(str(error_message))