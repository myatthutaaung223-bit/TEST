score = input("点数を入力してください：")

if int(score) >= 60:
    print("合格です！")
    print("点数は " + score + " です")
else:
    print("不合格です！")
print("点数は " + score + " です")  

print("solution 1")
#練習問題1:入力された数値が正の数かどうかを判定するプログラムを作成してください。 
#（※正の数:0より大きい数値） 
score=input("数値を入力してください:")  
if int(score) >= 0:
    print("正の数です！")
else:   
    if int(score) <0:
        print("正の数ではありません！") 



print("solution 2")
#練習問題2:入力された数値が10以上かどうかを判定するプログラムを作成してください。 
score=input("数値を入力してください:")
if int(score) >= 10:
    print("10以上です")
else:
    if int(score) <10:
        print("10未満です")



print("solution 3")
#練習問題3:入力された数値がちょうど100かどうかを判定するプログラムを作成してください。
score=input("数値を入力してください:")
if int(score) == 100:
    print("ちょうど100です")
else:
    print("100ではありません")


print("solution 4")
#練習問題4:入力された2つの数値の合計値が10以上かどうかを判定するプログラムを作成してください。 
math1=input("1つ目の数値を入力してください:")
math2=input("2つ目の数値を入力してください:")
if int(math1)+int(math2) >= 10:
    print("合計値は10以上です")
else:
    print("合計値は10未満です") 


print("solution 5")
#練習問題5:入力された2つの数値の合計値が20未満かどうかを判定するプログラムを作成してください。
math1=input("1つ目の数値を入力してください:")
math2=input("2つ目の数値を入力してください:")
if int(math1)+int(math2) < 20:
    print("合計値は20未満です")
else:
    print("合計値は20以上です") 


print("solution  6")
#練習問題６:入力された数値を2倍した値が50未満かどうかを判定するプログラムを作成してください。   
num=input("数値を入力してください:")
if int(num)*2 < 50:
    print("2倍した値は50未満です")
else:
    print("2倍した値は50以上です") 

print=("soliution 7")
#入力された文字列が「Python」かどうかを判定するプログラムを作成してください。 
text=input("文字列を入力してください:")
if text == "Python":
    print("入力された文字列は Pythonです")
else:
    print("入力された文字列は Pythonではありません")    

print("solution 8")
#入力された文字列が「PY11」かどうかを判定するプログラムを作成してください。
text=input("文字列を入力してください:")
if text == "PY11":
    print("入力された文字列は PY11です")    
else:
    print("入力された文字列は PY11ではありません")



print("solution 9")    
#入力された3つの数値の平均値が100以上かどうかを判定するプログラムを作成してください。
num1 = input("1つ目の数値を入力してください:")
num2 = input("2つ目の数値を入力してください:")
num3 = input("3つ目の数値を入力してください:")
average = (int(num1) + int(num2) + int(num3)) / 3
if average >= 100:
    print("平均値は100以上です")


print("solution 10")
#練習問題10:入力された2つの数値の積が50未満かどうかを判定するプログラムを作成してください。
math1=input("1つ目の数値を入力してください")
math2=input("2つ目の数値を入力してください")
average= (int(math1) + int(math2)) / 3
if average <=100:
    print=("2 つの積は50未満ではありません")





