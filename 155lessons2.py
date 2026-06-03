print("solution 1")
#練習問題1:ユーザーに自分の点数を入力させ、 
#80 点以上であれば「合格」、80点未満であれば「不合格」と出力してください。
score = input("点数を入力してください：")
if int(score) >= 80:
    print("合格です！")
else:
    print("不合格です！")   


    print("solution 2")
    #練習問題2:ユーザーに年齢を入力させ、18歳未満なら「未成年」、18歳以上なら「成人」と出力してください。
age = input("年齢を入力してください：")
if int(age) < 18:
    print("未成年です！")
else:
    print("成人です！")




print("solution 3")
#練習問題3:ユーザーに2つの整数を入力させ、大きい方の数値を出力してください。
num1 = input("1つ目の整数を入力してください：")
num2 = input("2つ目の整数を入力してください：")
if int(num1) > int(num2):
    print("大きい方の数値は", num1, "です！")
else:
    print("大きい方の数値は", num2, "です！")




print("solution 4")
#練習問題4:ユーザーに文字を入力させ、その文字列が「Python」であるかどうかを 
#判定するプログラムを作成してください。
text = input("文字を入力してください：")
if text == "Python":
    print("入力された文字列は Pythonです")        



print("solution 5")
#練習問題5:入力された数値が偶数か奇数かを判別するプログラムを作成してください。 
num = input("数値を入力してください：")
if int(num) % 2 == 0:
    print("入力された数値は偶数です")



print("solution 6")
# 練習問題6:ログインシステムを作成したい。入力されたIDが「nakao」、パスワードが「12345」の時に 
#ログインできるプログラムを作成してください。
user_id = input("IDを入力してください：")
password = input("パスワードを入力してください：")
if user_id == "nakao" and password == "12345":
    print("ログイン成功")
else:
    print("ログイン失敗desu")



print("solution 7")
#練習問題７:簡単なクイズアプリを作成してください。
question = input("日本の首都はどこですか？")
print("1.osaka")
print("2.tokyo")
print("3.kyoto")
answer = input("正しい答えを入力してください：")
if answer == "2":
    print("正解です！")





print("solution 8")
